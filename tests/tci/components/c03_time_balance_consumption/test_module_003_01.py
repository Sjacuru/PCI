"""Tests MODULE-003-01 — Time balance view (EPIC-003)."""

from __future__ import annotations

import unittest
from datetime import date, timedelta

from tci.components.c01_identity_household.module_001_02 import PrimaryRole
from tci.components.c01_identity_household.module_001_03 import upsert_child_profile
from tci.components.c02_scheduling_calendar.module_002_01 import build_weekly_schedule
from tci.components.c02_scheduling_calendar.module_002_02 import activate_weekly_pattern
from tci.components.c03_time_balance_consumption.module_003_01 import (
    build_balance_view,
    effective_allowed_minutes_for_day,
    format_signed_minutes_hhmm,
)


class Test_MODULE_003_01(unittest.TestCase):
    def setUp(self) -> None:
        self.child = upsert_child_profile(
            child_id=None,
            display_name="bal-child",
            picture_ref=None,
            actor_role=PrimaryRole.MOTHER,
        )
        sched = build_weekly_schedule([(2, 0)] * 7)
        activate_weekly_pattern(
            child_id=self.child.child_id,
            schedule=sched,
            effective_from=date(2026, 4, 6),
        )

    def test_fr008_hhmm_display(self) -> None:
        v = build_balance_view(120, 30)
        self.assertEqual(v.allowed_hhmm, "2:00")
        self.assertEqual(v.consumed_hhmm, "0:30")
        self.assertEqual(v.remaining_hhmm, "1:30")

    def test_fr012_negative_remaining_display(self) -> None:
        self.assertEqual(format_signed_minutes_hhmm(-45), "-0:45")

    def test_effective_allowed_with_carryover(self) -> None:
        mon = date(2026, 4, 6)
        tue = mon + timedelta(days=1)
        consumed = {mon: 30}
        self.assertEqual(
            effective_allowed_minutes_for_day(self.child.child_id, mon, consumed),
            120,
        )
        self.assertEqual(
            effective_allowed_minutes_for_day(self.child.child_id, tue, consumed),
            120 + 90,
        )
