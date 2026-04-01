"""Tests MODULE-003-03 — Adjustments + debt reset (EPIC-003)."""

from __future__ import annotations

import unittest
from datetime import date

from tci.components.c03_time_balance_consumption.module_003_03 import (
    adjustment_display_hhmm,
    apply_manual_adjustment,
    monday_debt_reset,
    net_after_adjustment,
)


class Test_MODULE_003_03(unittest.TestCase):
    def test_fr011_fr012_adjustment_and_negative(self) -> None:
        adj = apply_manual_adjustment(
            child_id="c1",
            actor_id="a1",
            delta_minutes=-90,
            reason="correction",
        )
        self.assertTrue(adj.adjustment_id)
        self.assertEqual(adjustment_display_hhmm(adj), "-1:30")
        self.assertEqual(net_after_adjustment(60, -90), -30)

    def test_fr013_monday_debt_reset(self) -> None:
        mon = date(2026, 4, 6)
        new_net, note = monday_debt_reset(
            calendar_date=mon,
            prior_net_minutes=-40,
            scheduled_allowance_monday_minutes=120,
        )
        self.assertEqual(new_net, 120)
        self.assertIn("FR-013", note)

    def test_fr013_not_monday_no_reset(self) -> None:
        tue = date(2026, 4, 7)
        new_net, _ = monday_debt_reset(
            calendar_date=tue,
            prior_net_minutes=-40,
            scheduled_allowance_monday_minutes=120,
        )
        self.assertEqual(new_net, -40)
