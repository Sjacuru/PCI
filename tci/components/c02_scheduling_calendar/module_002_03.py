"""
FILE: tci/components/c02_scheduling_calendar/module_002_03.py
MODULE: MODULE-002-03 — Day Resolution + Within-Week Carryover Semantics
EPIC: EPIC-002 — Scheduling & Time Allocation
RESPONSIBILITY: Map calendar dates to Mon–Sun axis and within-week carryover; no Sunday→Monday carry (FR-007, FR-010).
EXPORTS: dow_index_monday_zero; monday_of_week_containing; sunday_of_week_containing; same_week; scheduled_minutes_for_date; carryover_minutes_eligible_for_next_day
DEPENDS_ON: MODULE-002-02
ACCEPTANCE_CRITERIA:
  - [ ] For any selected date, the system uses the active day-of-week configuration to determine that date’s available time (FR-007).
  - [ ] Week boundary is treated as Monday–Sunday for scheduling resolution (FR-007).
  - [ ] Unused daily time is added to the next day’s available balance within the same Monday–Sunday week (FR-010).
  - [ ] Unused time remaining at end of Sunday does not carry into Monday (FR-010).
HUMAN_REVIEW: No
"""

from __future__ import annotations

from datetime import date, timedelta

from tci.components.c02_scheduling_calendar.module_002_02 import resolve_active_schedule


def dow_index_monday_zero(d: date) -> int:
    return d.weekday()


def monday_of_week_containing(d: date) -> date:
    return d - timedelta(days=dow_index_monday_zero(d))


def sunday_of_week_containing(d: date) -> date:
    return monday_of_week_containing(d) + timedelta(days=6)


def same_week(a: date, b: date) -> bool:
    return monday_of_week_containing(a) == monday_of_week_containing(b)


def scheduled_minutes_for_date(child_id: str, d: date) -> int | None:
    sched = resolve_active_schedule(child_id, d)
    if sched is None:
        return None
    return sched.minutes_for_dow(dow_index_monday_zero(d))


def carryover_minutes_eligible_for_next_day(
    unused_minutes: int,
    from_date: date,
    to_date: date,
) -> int:
    if unused_minutes <= 0:
        return 0
    if to_date != from_date + timedelta(days=1):
        return 0
    if dow_index_monday_zero(from_date) == 6:
        return 0
    if not same_week(from_date, to_date):
        return 0
    return unused_minutes
