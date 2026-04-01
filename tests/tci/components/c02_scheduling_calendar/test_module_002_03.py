"""Tests MODULE-002-03 — Day resolution + carryover (EPIC-002)."""

from __future__ import annotations

import unittest
from datetime import date, timedelta

from tci.components.c01_identity_household.module_001_02 import PrimaryRole
from tci.components.c01_identity_household.module_001_03 import upsert_child_profile
from tci.components.c02_scheduling_calendar.module_002_01 import build_weekly_schedule
from tci.components.c02_scheduling_calendar.module_002_02 import activate_weekly_pattern
from tci.components.c02_scheduling_calendar.module_002_03 import (
    carryover_minutes_eligible_for_next_day,
    dow_index_monday_zero,
    monday_of_week_containing,
    same_week,
    scheduled_minutes_for_date,
    sunday_of_week_containing,
)


class Test_MODULE_002_03(unittest.TestCase):
    def setUp(self) -> None:
        self.child = upsert_child_profile(
            child_id=None,
            display_name="carry-child",
            picture_ref=None,
            actor_role=PrimaryRole.MOTHER,
        )
        sched = build_weekly_schedule([(1, 0)] * 7)
        activate_weekly_pattern(
            child_id=self.child.child_id,
            schedule=sched,
            effective_from=date(2026, 1, 1),
        )

    def test_fr007_dow_and_week_bounds(self) -> None:
        d = date(2026, 4, 8)
        self.assertEqual(dow_index_monday_zero(d), 2)
        mon = monday_of_week_containing(d)
        sun = sunday_of_week_containing(d)
        self.assertEqual(mon.weekday(), 0)
        self.assertEqual(sun - mon, timedelta(days=6))

    def test_fr007_scheduled_minutes(self) -> None:
        self.assertEqual(scheduled_minutes_for_date(self.child.child_id, date(2026, 4, 6)), 60)

    def test_fr010_carryover_within_week(self) -> None:
        mon = date(2026, 4, 6)
        tue = mon + timedelta(days=1)
        self.assertEqual(carryover_minutes_eligible_for_next_day(15, mon, tue), 15)

    def test_fr010_no_carry_sunday_to_monday(self) -> None:
        sun = date(2026, 4, 12)
        mon = sun + timedelta(days=1)
        self.assertFalse(same_week(sun, mon))
        self.assertEqual(carryover_minutes_eligible_for_next_day(20, sun, mon), 0)
