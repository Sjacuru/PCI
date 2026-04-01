"""
FILE: tci/components/c04_sessions_stop_state/module_004_01.py
MODULE: MODULE-004-01 — Session Request Classification (Normal vs Exceptional)
EPIC: EPIC-004 — Session Governance
RESPONSIBILITY: Classify session requests deterministically as normal vs exceptional using schedule/day status, available time, and allowed hours (9:00 AM–9:00 PM).
EXPORTS: ALLOWED_SESSION_START_MINUTE; ALLOWED_SESSION_END_MINUTE; ClassificationKind; SessionRequestInput; ClassificationResult; classify_session_request
DEPENDS_ON: MODULE-002-03; MODULE-003-01
ACCEPTANCE_CRITERIA:
  - [ ] A session request is auto-approved only when (a) scheduled day, (b) sufficient available time, and (c) start time within 9:00 AM–9:00 PM (FR-014).
  - [ ] The system records the auto-approval with timestamp (FR-014).
  - [ ] Any session request that violates at least one of the exceptional conditions is flagged exceptional and routed to the Judge (FR-015).
  - [ ] An exceptional session does not start until a mother approval event is recorded (FR-015).
HUMAN_REVIEW: No
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date, datetime, timezone
from enum import Enum
from uuid import uuid4


ALLOWED_SESSION_START_MINUTE = 9 * 60
ALLOWED_SESSION_END_MINUTE = 21 * 60


class ClassificationKind(str, Enum):
    NORMAL_AUTO = "normal_auto_approved"
    EXCEPTIONAL = "exceptional"


@dataclass(frozen=True)
class SessionRequestInput:
    request_id: str
    child_id: str
    request_local_date: date
    start_minute_of_day: int
    requested_duration_minutes: int
    scheduled_minutes_for_date: int | None
    remaining_available_minutes: int | None


@dataclass(frozen=True)
class ClassificationResult:
    kind: ClassificationKind
    auto_approval_id: str | None
    auto_approval_at_utc: datetime | None
    route_to_judge: bool
    reasons: tuple[str, ...]


def classify_session_request(inp: SessionRequestInput) -> ClassificationResult:
    reasons: list[str] = []
    ok_scheduled = inp.scheduled_minutes_for_date is not None and inp.scheduled_minutes_for_date > 0
    if not ok_scheduled:
        reasons.append("not a scheduled day (no positive allowance)")
    ok_time = (
        inp.remaining_available_minutes is not None
        and inp.remaining_available_minutes >= inp.requested_duration_minutes
    )
    if not ok_time:
        reasons.append("insufficient remaining available time")
    ok_hours = ALLOWED_SESSION_START_MINUTE <= inp.start_minute_of_day <= ALLOWED_SESSION_END_MINUTE
    if not ok_hours:
        reasons.append("start outside 9:00–21:00 local window")

    if ok_scheduled and ok_time and ok_hours:
        now = datetime.now(timezone.utc)
        return ClassificationResult(
            kind=ClassificationKind.NORMAL_AUTO,
            auto_approval_id=str(uuid4()),
            auto_approval_at_utc=now,
            route_to_judge=False,
            reasons=(),
        )

    return ClassificationResult(
        kind=ClassificationKind.EXCEPTIONAL,
        auto_approval_id=None,
        auto_approval_at_utc=None,
        route_to_judge=True,
        reasons=tuple(reasons),
    )
