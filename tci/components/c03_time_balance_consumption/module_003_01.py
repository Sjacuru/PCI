"""
FILE: tci/components/c03_time_balance_consumption/module_003_01.py
MODULE: MODULE-003-01 — Time Balance View Model (Allowed vs Consumed, HH:MM)
EPIC: EPIC-003 — Time Balance & Debt Management
RESPONSIBILITY: Combine schedule-derived allowance, within-week carryover, and consumed minutes into HH:MM display fields (FR-008).
EXPORTS: BalanceView; effective_allowed_minutes_for_day; format_signed_minutes_hhmm; remaining_minutes; build_balance_view
DEPENDS_ON: MODULE-002-03
ACCEPTANCE_CRITERIA:
  - [ ] The system displays available time and consumed time for a selected child/date (FR-008).
  - [ ] Both values are expressed in HH:MM format (FR-008).
HUMAN_REVIEW: No
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date, timedelta

from tci.components.c02_scheduling_calendar.module_002_03 import (
    carryover_minutes_eligible_for_next_day,
    monday_of_week_containing,
    scheduled_minutes_for_date,
)


@dataclass(frozen=True)
class BalanceView:
    allowed_hhmm: str
    consumed_hhmm: str
    remaining_hhmm: str


def format_signed_minutes_hhmm(total_minutes: int) -> str:
    sign = "-" if total_minutes < 0 else ""
    m = abs(total_minutes)
    h, mm = divmod(m, 60)
    return f"{sign}{h:d}:{mm:02d}"


def effective_allowed_minutes_for_day(
    child_id: str,
    d: date,
    consumed_by_date: dict[date, int],
) -> int | None:
    mon = monday_of_week_containing(d)
    allowed_acc: dict[date, int] = {}
    cur = mon
    while cur <= d:
        base = scheduled_minutes_for_date(child_id, cur)
        if base is None:
            return None
        carry_in = 0
        if cur > mon:
            p = cur - timedelta(days=1)
            unused = max(0, allowed_acc[p] - consumed_by_date.get(p, 0))
            carry_in = carryover_minutes_eligible_for_next_day(unused, p, cur)
        allowed_acc[cur] = base + carry_in
        cur += timedelta(days=1)
    return allowed_acc[d]


def remaining_minutes(allowed: int, consumed: int) -> int:
    return allowed - consumed


def build_balance_view(allowed_minutes: int, consumed_minutes: int) -> BalanceView:
    rem = remaining_minutes(allowed_minutes, consumed_minutes)
    return BalanceView(
        allowed_hhmm=format_signed_minutes_hhmm(allowed_minutes),
        consumed_hhmm=format_signed_minutes_hhmm(consumed_minutes),
        remaining_hhmm=format_signed_minutes_hhmm(rem),
    )
