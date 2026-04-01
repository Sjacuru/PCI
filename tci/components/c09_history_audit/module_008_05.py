"""
FILE: tci/components/c09_history_audit/module_008_05.py
MODULE: MODULE-008-05 — Final Decision Logging Contract + Origin Linkage
EPIC: EPIC-008 — Observations & History
RESPONSIBILITY: Log final decisions with summary, actor, timestamp and maintain cross-references to originating requests/cases.
EXPORTS: OriginLink; FinalDecisionAuditLog; origin_link; log_final_decision_audit; list_final_decision_logs_for_child
DEPENDS_ON: MODULE-008-01; Cross-Epic: MODULE-005-04 (domain decision record fields; no runtime import required)
ACCEPTANCE_CRITERIA:
  - [ ] Each final decision record includes decision summary, final actor identity, date, and time (FR-043).
  - [ ] Decision records are cross-referenced to their related request or case (FR-043).
HUMAN_REVIEW: No
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from uuid import uuid4


@dataclass(frozen=True)
class OriginLink:
    """Exactly one origin arm should be set when logging a decision tied to EPIC-005."""

    request_id: str | None = None
    case_id: str | None = None

    def __post_init__(self) -> None:
        if (self.request_id is None) == (self.case_id is None):
            raise ValueError("OriginLink requires exactly one of request_id or case_id")


def origin_link(
    *,
    request_id: str | None = None,
    case_id: str | None = None,
) -> OriginLink:
    return OriginLink(request_id=request_id, case_id=case_id)


@dataclass(frozen=True)
class FinalDecisionAuditLog:
    log_id: str
    decision_id: str
    decision_summary: str
    actor_id: str
    decided_at_utc: datetime
    origin: OriginLink
    child_id: str


_final_decision_logs: list[FinalDecisionAuditLog] = []


def log_final_decision_audit(
    *,
    decision_id: str,
    decision_summary: str,
    actor_id: str,
    origin: OriginLink,
    child_id: str,
    at: datetime | None = None,
) -> FinalDecisionAuditLog:
    rec = FinalDecisionAuditLog(
        log_id=str(uuid4()),
        decision_id=decision_id,
        decision_summary=decision_summary,
        actor_id=actor_id,
        decided_at_utc=at or datetime.now(timezone.utc),
        origin=origin,
        child_id=child_id,
    )
    _final_decision_logs.append(rec)
    return rec


def list_final_decision_logs_for_child(child_id: str) -> tuple[FinalDecisionAuditLog, ...]:
    return tuple(r for r in _final_decision_logs if r.child_id == child_id)


def _reset_final_decision_logs_for_testing() -> None:
    _final_decision_logs.clear()
