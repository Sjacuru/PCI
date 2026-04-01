"""Tests MODULE-002-01 — Weekly schedule (EPIC-002)."""

from __future__ import annotations

import unittest

from tci.components.c02_scheduling_calendar.module_002_01 import (
    build_weekly_schedule,
    format_minutes_hhmm,
    minutes_from_hhmm,
    validate_weekly_schedule,
    WeeklySchedule,
)


class Test_MODULE_002_01(unittest.TestCase):
    def test_fr005_hhmm_round_trip(self) -> None:
        self.assertEqual(minutes_from_hhmm(1, 30), 90)
        self.assertEqual(format_minutes_hhmm(90), "1:30")

    def test_fr005_seven_day_schedule(self) -> None:
        day = (1, 0)
        sched = build_weekly_schedule([day] * 7)
        self.assertEqual(sched.mon, 60)
        validate_weekly_schedule(sched)

    def test_fr005_rejects_negative(self) -> None:
        with self.assertRaises(ValueError):
            validate_weekly_schedule(WeeklySchedule(-1, 0, 0, 0, 0, 0, 0))
