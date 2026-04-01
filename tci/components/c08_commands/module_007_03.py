"""
FILE: tci/components/c08_commands/module_007_03.py
MODULE: MODULE-007-03 — Clarification Contract (Unsupported/Ambiguous)
EPIC: EPIC-007 — Voice & Direct Command Interface
RESPONSIBILITY: Prevent execution of unsupported/ambiguous commands and return a clarification request with options.
EXPORTS: interpretation_result, clarification_request
DEPENDS_ON: MODULE-007-02
ACCEPTANCE_CRITERIA:
  - [ ] When a voice command cannot be mapped to a supported action or is ambiguous, no state-changing action is recorded (FR-026).
  - [ ] The system returns a clarification request with options for the mother to choose from (FR-026).
HUMAN_REVIEW: No
"""

from __future__ import annotations

from dataclasses import dataclass

from tci.components.c08_commands.module_007_02 import RouteResult


@dataclass(frozen=True)
class InterpretationResult:
    """Whether downstream execution may change system state (False until clarified)."""

    allows_state_changing_execution: bool
    understood_summary: str


@dataclass(frozen=True)
class ClarificationRequest:
    """Mother-facing disambiguation payload (FR-026)."""

    prompt: str
    options: tuple[str, ...]


interpretation_result = InterpretationResult
clarification_request = ClarificationRequest


def resolve_clarification_need(
    route: RouteResult,
    *,
    understood_summary: str,
) -> tuple[InterpretationResult, ClarificationRequest | None]:
    """
    FR-026: ambiguous/unsupported routes do not authorize execution; return option list from MODULE-007-02.
    """
    if route.ambiguous:
        return (
            InterpretationResult(
                allows_state_changing_execution=False,
                understood_summary=understood_summary,
            ),
            ClarificationRequest(
                prompt="That command was unclear. Pick one of the supported actions:",
                options=route.clarification_options,
            ),
        )
    return (
        InterpretationResult(
            allows_state_changing_execution=True,
            understood_summary=understood_summary,
        ),
        None,
    )
