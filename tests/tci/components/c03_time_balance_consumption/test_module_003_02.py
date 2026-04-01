"""Tests MODULE-003-02 — Consumption ledger (EPIC-003)."""

from __future__ import annotations

import unittest
from datetime import datetime, timedelta, timezone

from tci.components.c03_time_balance_consumption.module_003_02 import (
    append_ten_minute_tick,
    assert_one_ledger_per_session,
    elapsed_consumed_minutes,
    register_session_ledger,
    total_logged_minutes,
)


class Test_MODULE_003_02(unittest.TestCase):
    def test_fr009_one_ledger_per_session(self) -> None:
        t0 = datetime(2026, 4, 1, 12, 0, tzinfo=timezone.utc)
        register_session_ledger("s1", t0)
        with self.assertRaises(ValueError):
            assert_one_ledger_per_session("s1")

    def test_fr009_elapsed_minutes_retroactive_start(self) -> None:
        start = datetime(2026, 4, 1, 10, 0, tzinfo=timezone.utc)
        now = datetime(2026, 4, 1, 10, 25, tzinfo=timezone.utc)
        register_session_ledger("s2", start)
        self.assertEqual(elapsed_consumed_minutes("s2", now), 25)

    def test_fr009_ten_minute_ticks_logged(self) -> None:
        t0 = datetime(2026, 4, 1, 12, 0, tzinfo=timezone.utc)
        register_session_ledger("s3", t0)
        append_ten_minute_tick("s3", t0 + timedelta(minutes=10))
        append_ten_minute_tick("s3", t0 + timedelta(minutes=20))
        self.assertEqual(total_logged_minutes("s3"), 20)
