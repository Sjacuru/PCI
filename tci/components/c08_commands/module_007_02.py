"""
FILE: tci/components/c08_commands/module_007_02.py
MODULE: MODULE-007-02 — Supported Command Type Mapping + Routing Contract
EPIC: EPIC-007 — Voice & Direct Command Interface
RESPONSIBILITY: Map a command submission to one of six PRD-defined command types and route to the correct domain handler contract.
EXPORTS: CommandType; ROUTE_CONFIDENCE_THRESHOLD; RouteResult; route_command; all_command_types
DEPENDS_ON: MODULE-007-01
ACCEPTANCE_CRITERIA:
  - [ ] All six command types can be invoked via voice or direct input (FR-103).
  - [ ] Ambiguous commands return clarification options rather than executing (FR-103).
HUMAN_REVIEW: No — FR-103 is locked in code: `ROUTE_CONFIDENCE_THRESHOLD` (≥95%), no handler or
  execution path when `command_type` is None or confidence is below threshold, and clarification
  lists all six types; verified by `tests/tci/components/c08_commands/test_module_007_02.py`.
  Gate formally cleared 2026-04-01 (see `Plan/PIPELINE.md` module review log).
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum


class CommandType(str, Enum):
    """PRD FR-103 — six supported command types (labels only)."""

    TIME_ADJUSTMENT = "time_adjustment"
    OBSERVATION_LOG = "observation_log"
    JUDGE_REQUEST = "judge_request"
    REQUEST_DECISION = "request_decision"
    SESSION_CONTROL = "session_control"
    INFORMATION_QUERY = "information_query"


# PRD: ≥95% confidence for routing; below that → clarification (FR-103).
ROUTE_CONFIDENCE_THRESHOLD = 0.95

_HANDLER_KEYS: dict[CommandType, str] = {
    CommandType.TIME_ADJUSTMENT: "handler:time_adjustment",
    CommandType.OBSERVATION_LOG: "handler:observation_log",
    CommandType.JUDGE_REQUEST: "handler:judge_request",
    CommandType.REQUEST_DECISION: "handler:request_decision",
    CommandType.SESSION_CONTROL: "handler:session_control",
    CommandType.INFORMATION_QUERY: "handler:information_query",
}


@dataclass(frozen=True)
class RouteResult:
    command_type: CommandType | None
    handler_key: str | None
    confidence: float
    ambiguous: bool
    clarification_options: tuple[str, ...]


def route_command(
    command_type: CommandType | None,
    confidence: float,
    *,
    raw_input: str = "",
) -> RouteResult:
    """
    Map interpreted command to a handler key. If confidence is below threshold,
    do not route — return clarification options (no execution).
    """
    _ = raw_input  # reserved for future NLP; contract only
    if command_type is None or confidence < ROUTE_CONFIDENCE_THRESHOLD:
        opts = tuple(ct.value for ct in CommandType)
        return RouteResult(
            command_type=None,
            handler_key=None,
            confidence=confidence,
            ambiguous=True,
            clarification_options=opts,
        )
    return RouteResult(
        command_type=command_type,
        handler_key=_HANDLER_KEYS[command_type],
        confidence=confidence,
        ambiguous=False,
        clarification_options=(),
    )


def all_command_types() -> tuple[CommandType, ...]:
    return tuple(CommandType)
