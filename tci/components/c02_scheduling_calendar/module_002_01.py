"""
FILE: tci/components/c02_scheduling_calendar/module_002_01.py
MODULE: MODULE-002-01 — Weekly Schedule Definition (Mon–Sun, HH:MM)
EPIC: EPIC-002 — Scheduling & Time Allocation
RESPONSIBILITY: Represent per-child Monday–Sunday daily allowances as minutes and round-trip HH:MM formatting (FR-005, FR-007 week axis).
EXPORTS: DOW_MON0_MONDAY; WeeklySchedule; minutes_from_hhmm; format_minutes_hhmm; build_weekly_schedule; validate_weekly_schedule
DEPENDS_ON: MODULE-001-03
ACCEPTANCE_CRITERIA:
  - [ ] An admin can set a Monday–Sunday schedule for a selected child and save it (FR-005).
  - [ ] Saved values are displayed consistently as HH:MM for all users (FR-005).
HUMAN_REVIEW: No
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Sequence


DOW_MON0_MONDAY = 0
DOW_MON0_SUNDAY = 6


@dataclass(frozen=True)
class WeeklySchedule:
    mon: int
    tue: int
    wed: int
    thu: int
    fri: int
    sat: int
    sun: int

    def as_tuple(self) -> tuple[int, ...]:
        return (self.mon, self.tue, self.wed, self.thu, self.fri, self.sat, self.sun)

    def minutes_for_dow(self, dow_mon0: int) -> int:
        if dow_mon0 < 0 or dow_mon0 > 6:
            raise ValueError("dow_mon0 must be 0..6 (Mon..Sun)")
        return self.as_tuple()[dow_mon0]


def minutes_from_hhmm(hours: int, minutes: int) -> int:
    if hours < 0 or minutes < 0 or minutes >= 60:
        raise ValueError("Invalid HH:MM components")
    return hours * 60 + minutes


def format_minutes_hhmm(total_minutes: int) -> str:
    if total_minutes < 0:
        raise ValueError("Use signed formatting for negative values")
    h, m = divmod(total_minutes, 60)
    return f"{h:d}:{m:02d}"


def build_weekly_schedule(days: Sequence[tuple[int, int]]) -> WeeklySchedule:
    if len(days) != 7:
        raise ValueError("Expected 7 day values (Mon–Sun)")
    mins = tuple(minutes_from_hhmm(h, m) for h, m in days)
    return WeeklySchedule(*mins)


def validate_weekly_schedule(schedule: WeeklySchedule) -> None:
    for i, m in enumerate(schedule.as_tuple()):
        if m < 0:
            raise ValueError(f"FR-005: day index {i} cannot be negative")
