"""Tests MODULE-002-02 — Active schedule pattern (EPIC-002)."""

from __future__ import annotations

import unittest
from datetime import date

from tci.components.c01_identity_household.module_001_02 import PrimaryRole
from tci.components.c01_identity_household.module_001_03 import upsert_child_profile
from tci.components.c02_scheduling_calendar.module_002_01 import build_weekly_schedule
from tci.components.c02_scheduling_calendar.module_002_02 import (
    activate_weekly_pattern,
    resolve_active_schedule,
)


class Test_MODULE_002_02(unittest.TestCase):
    def setUp(self) -> None:
        self.child = upsert_child_profile(
            child_id=None,
            display_name="sched-child",
            picture_ref=None,
            actor_role=PrimaryRole.MOTHER,
        )

    def test_fr006_active_until_replaced(self) -> None:
        sched = build_weekly_schedule([(1, 0)] * 7)
        d0 = date(2026, 4, 6)
        activate_weekly_pattern(child_id=self.child.child_id, schedule=sched, effective_from=d0)
        self.assertIsNotNone(resolve_active_schedule(self.child.child_id, date(2026, 4, 20)))

    def test_requires_child_profile(self) -> None:
        sched = build_weekly_schedule([(1, 0)] * 7)
        with self.assertRaises(ValueError):
            activate_weekly_pattern(
                child_id="no-such-child",
                schedule=sched,
                effective_from=date(2026, 1, 1),
            )
