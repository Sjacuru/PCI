"""
FILE: tci/components/c09_history_audit/module_008_04.py
MODULE: MODULE-008-04 — Time Change Logging Contract
EPIC: EPIC-008 — Observations & History
RESPONSIBILITY: Log all time changes with actor, reason, and timestamp and distinguish manual adjustments from automatic consumption logs.
EXPORTS: TimeChangeKind; TimeChangeLogRecord; time_change_event; list_time_changes_for_child
DEPENDS_ON: MODULE-008-01
ACCEPTANCE_CRITERIA:
  - [ ] Each time adjustment record includes affected child, changed amount (HH:MM), actor identity, reason, date, and time (FR-042).
  - [ ] Automatic session consumption logs are distinguishable from manual adjustments (FR-042).
HUMAN_REVIEW: No
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from enum import Enum
from uuid import uuid4


class TimeChangeKind(str, Enum):
    MANUAL_ADJUSTMENT = "manual_adjustment"
    SESSION_CONSUMPTION = "session_consumption"


@dataclass(frozen=True)
class TimeChangeLogRecord:
    log_id: str
    child_id: str
    amount_hhmm: str
    actor_id: str
    reason: str
    recorded_at_utc: datetime
    change_kind: TimeChangeKind
    link_to_origin: str | None


_time_change_logs: list[TimeChangeLogRecord] = []


def time_change_event(
    *,
    child_id: str,
    amount_hhmm: str,
    actor_id: str,
    reason: str,
    change_kind: TimeChangeKind,
    link_to_origin: str | None = None,
    at: datetime | None = None,
) -> TimeChangeLogRecord:
    rec = TimeChangeLogRecord(
        log_id=str(uuid4()),
        child_id=child_id,
        amount_hhmm=amount_hhmm,
        actor_id=actor_id,
        reason=reason,
        recorded_at_utc=at or datetime.now(timezone.utc),
        change_kind=change_kind,
        link_to_origin=link_to_origin,
    )
    _time_change_logs.append(rec)
    return rec


def list_time_changes_for_child(child_id: str) -> tuple[TimeChangeLogRecord, ...]:
    return tuple(r for r in _time_change_logs if r.child_id == child_id)


def _reset_time_change_logs_for_testing() -> None:
    _time_change_logs.clear()
