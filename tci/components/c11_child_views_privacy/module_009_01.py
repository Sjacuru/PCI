"""
FILE: tci/components/c11_child_views_privacy/module_009_01.py
MODULE: MODULE-009-01 — Child Status View Contract (Balance/Schedule/Requests/Decision Summaries)
EPIC: EPIC-009 — Child Views & Privacy
RESPONSIBILITY: Define the child-visible data contract for remaining time, schedule, submitted requests, and final decision summaries, using HH:MM and clear language constraints.
EXPORTS: ChildStatusView; ChildVisibleTimeRequest; ChildVisibleDecisionSummary; build_child_status_view; CHILD_VIEW_HELP_COPY
DEPENDS_ON: MODULE-002-01; MODULE-002-02; MODULE-003-01; MODULE-005-01; MODULE-008-05
ACCEPTANCE_CRITERIA:
  - [ ] Child view includes only the child’s own time balance, weekly schedule, request list with status, and linked final decision summaries (FR-038).
  - [ ] Display uses HH:MM time and clear, non-jargon language suitable for children (FR-038).
  - [ ] Child view exposes only the child-relevant categories defined by FR-038/FR-039 and no admin-only controls (NFR-003).
  - [ ] Time is displayed in HH:MM consistently across child views (NFR-003).
HUMAN_REVIEW: No
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date, datetime

from tci.components.c02_scheduling_calendar.module_002_01 import WeeklySchedule, format_minutes_hhmm
from tci.components.c02_scheduling_calendar.module_002_02 import resolve_active_schedule
from tci.components.c03_time_balance_consumption.module_003_01 import (
    BalanceView,
    build_balance_view,
    effective_allowed_minutes_for_day,
)
from tci.components.c05_requests_cases_decisions.module_005_01 import (
    TimeRequestRecord,
    TimeRequestStatus,
    list_admin_review_queue,
)
from tci.components.c09_history_audit.module_008_05 import list_final_decision_logs_for_child

_DOW_LABELS = (
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
    "Sunday",
)

CHILD_VIEW_HELP_COPY = (
    "Your time is shown in hours and minutes, like 1:30 (one hour and thirty minutes). "
    "This screen only shows your balance, schedule, your own requests, and decision summaries."
)


@dataclass(frozen=True)
class ChildVisibleTimeRequest:
    request_id: str
    requested_hhmm: str
    status_plain: str
    submitted_at_utc: datetime


@dataclass(frozen=True)
class ChildVisibleDecisionSummary:
    decision_id: str
    summary_plain: str
    decided_at_utc: datetime


@dataclass(frozen=True)
class ChildStatusView:
    child_id: str
    as_of_date: date
    balance: BalanceView | None
    schedule_lines: tuple[str, ...]
    time_requests: tuple[ChildVisibleTimeRequest, ...]
    decision_summaries: tuple[ChildVisibleDecisionSummary, ...]
    help_copy: str


def _plain_status(status: TimeRequestStatus) -> str:
    if status == TimeRequestStatus.SUBMITTED:
        return "Waiting for review"
    if status == TimeRequestStatus.AWAITING_FINAL_DECISION:
        return "Waiting for a final answer"
    return "Closed"


def _weekly_schedule_lines(schedule: WeeklySchedule) -> tuple[str, ...]:
    lines: list[str] = []
    for i, label in enumerate(_DOW_LABELS):
        mm = schedule.minutes_for_dow(i)
        lines.append(f"{label}: {format_minutes_hhmm(mm)} allowed each day")
    return tuple(lines)


def build_child_status_view(
    *,
    child_id: str,
    as_of_date: date,
    consumed_minutes_by_date: dict[date, int],
    closed_requests_for_child: tuple[TimeRequestRecord, ...] = (),
) -> ChildStatusView:
    """
    Assemble the FR-038 child status dataset for one child and date.

    Open time requests are taken from MODULE-005-01 admin queue filtered to this child.
    Decided requests are not kept in that queue; pass them via ``closed_requests_for_child``
    when the integration layer has them (e.g. from persistence).
    """
    allowed = effective_allowed_minutes_for_day(child_id, as_of_date, consumed_minutes_by_date)
    consumed = consumed_minutes_by_date.get(as_of_date, 0)
    balance: BalanceView | None
    if allowed is None:
        balance = None
    else:
        balance = build_balance_view(allowed, consumed)

    sched = resolve_active_schedule(child_id, as_of_date)
    schedule_lines = _weekly_schedule_lines(sched) if sched is not None else ()

    open_for_child = tuple(
        r for r in list_admin_review_queue() if r.child_id == child_id
    )
    by_id = {r.request_id: r for r in open_for_child}
    for r in closed_requests_for_child:
        if r.child_id == child_id:
            by_id[r.request_id] = r
    merged_requests = tuple(sorted(by_id.values(), key=lambda x: x.submitted_at_utc))

    req_rows = tuple(
        ChildVisibleTimeRequest(
            request_id=r.request_id,
            requested_hhmm=r.requested_hhmm,
            status_plain=_plain_status(r.status),
            submitted_at_utc=r.submitted_at_utc,
        )
        for r in merged_requests
    )

    decisions = list_final_decision_logs_for_child(child_id)
    dec_rows = tuple(
        ChildVisibleDecisionSummary(
            decision_id=d.decision_id,
            summary_plain=d.decision_summary,
            decided_at_utc=d.decided_at_utc,
        )
        for d in decisions
    )

    return ChildStatusView(
        child_id=child_id,
        as_of_date=as_of_date,
        balance=balance,
        schedule_lines=schedule_lines,
        time_requests=req_rows,
        decision_summaries=dec_rows,
        help_copy=CHILD_VIEW_HELP_COPY,
    )
