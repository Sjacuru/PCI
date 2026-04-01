"""
FILE: tci/components/c09_history_audit/module_008_03.py
MODULE: MODULE-008-03 — Command History Logging Contract
EPIC: EPIC-008 — Observations & History
RESPONSIBILITY: Log all submitted commands (voice or direct) with actor, input mode, timestamp, interpreted intent, and outcome state linkage.
EXPORTS: CommandInputMode; CommandHistoryLogRecord; log_command_submission; list_command_logs
DEPENDS_ON: MODULE-008-01
ACCEPTANCE_CRITERIA:
  - [ ] Each submitted command generates a history entry containing actor, input mode, timestamp, interpreted intent, and resulting outcome state (FR-041).
  - [ ] Commands submitted via voice and direct input are both logged (FR-041).
HUMAN_REVIEW: No
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from enum import Enum
from uuid import uuid4


class CommandInputMode(str, Enum):
    VOICE = "voice"
    DIRECT = "direct"


@dataclass(frozen=True)
class CommandHistoryLogRecord:
    command_id: str
    actor_id: str
    input_mode: CommandInputMode
    submitted_at_utc: datetime
    interpreted_intent: str
    outcome_state: str


_command_logs: list[CommandHistoryLogRecord] = []


def log_command_submission(
    *,
    actor_id: str,
    input_mode: CommandInputMode,
    interpreted_intent: str,
    outcome_state: str,
    at: datetime | None = None,
) -> CommandHistoryLogRecord:
    rec = CommandHistoryLogRecord(
        command_id=str(uuid4()),
        actor_id=actor_id,
        input_mode=input_mode,
        submitted_at_utc=at or datetime.now(timezone.utc),
        interpreted_intent=interpreted_intent,
        outcome_state=outcome_state,
    )
    _command_logs.append(rec)
    return rec


def list_command_logs() -> tuple[CommandHistoryLogRecord, ...]:
    return tuple[CommandHistoryLogRecord, ...](_command_logs)


def _reset_command_logs_for_testing() -> None:
    _command_logs.clear()
