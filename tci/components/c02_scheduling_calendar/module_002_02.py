"""
FILE: tci/components/c02_scheduling_calendar/module_002_02.py
MODULE: MODULE-002-02 — Schedule Replication / Active Pattern
EPIC: EPIC-002 — Scheduling & Time Allocation
RESPONSIBILITY: Model an active weekly pattern effective from a date until replaced (FR-006).
EXPORTS: ActiveWeeklyPattern; activate_weekly_pattern; resolve_active_schedule
DEPENDS_ON: MODULE-002-01
ACCEPTANCE_CRITERIA:
  - [ ] An admin can apply a saved weekly schedule as the ongoing active pattern beyond the current week (FR-006).
  - [ ] The schedule remains active for future matching days until replaced (FR-006).
HUMAN_REVIEW: No
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date
from uuid import uuid4

from tci.components.c01_identity_household.module_001_03 import get_child_profile
from tci.components.c02_scheduling_calendar.module_002_01 import WeeklySchedule


@dataclass(frozen=True)
class ActiveWeeklyPattern:
    pattern_id: str
    child_id: str
    schedule: WeeklySchedule
    effective_from: date


_patterns: dict[str, ActiveWeeklyPattern] = {}
_child_active: dict[str, str] = {}


def activate_weekly_pattern(
    *,
    child_id: str,
    schedule: WeeklySchedule,
    effective_from: date,
    pattern_id: str | None = None,
) -> ActiveWeeklyPattern:
    if get_child_profile(child_id) is None:
        raise ValueError(
            "MODULE-002-01/02: child profile must exist (MODULE-001-03) before activating schedule"
        )
    pid = pattern_id or str(uuid4())
    p = ActiveWeeklyPattern(
        pattern_id=pid,
        child_id=child_id,
        schedule=schedule,
        effective_from=effective_from,
    )
    _patterns[pid] = p
    _child_active[child_id] = pid
    return p


def resolve_active_schedule(child_id: str, on_date: date) -> WeeklySchedule | None:
    pid = _child_active.get(child_id)
    if pid is None:
        return None
    p = _patterns[pid]
    if on_date < p.effective_from:
        return None
    return p.schedule
