"""Tests MODULE-004-01 — Session classification (EPIC-004)."""

from __future__ import annotations

import unittest
from datetime import date

from tci.components.c04_sessions_stop_state.module_004_01 import (
    ALLOWED_SESSION_END_MINUTE,
    ALLOWED_SESSION_START_MINUTE,
    ClassificationKind,
    SessionRequestInput,
    classify_session_request,
)


class Test_MODULE_004_01(unittest.TestCase):
    def test_fr014_normal_auto_records_approval(self) -> None:
        inp = SessionRequestInput(
            request_id="r1",
            child_id="c1",
            request_local_date=date(2026, 4, 6),
            start_minute_of_day=10 * 60,
            requested_duration_minutes=30,
            scheduled_minutes_for_date=120,
            remaining_available_minutes=60,
        )
        out = classify_session_request(inp)
        self.assertEqual(out.kind, ClassificationKind.NORMAL_AUTO)
        self.assertIsNotNone(out.auto_approval_at_utc)
        self.assertFalse(out.route_to_judge)

    def test_fr015_exceptional_when_not_scheduled_day(self) -> None:
        inp = SessionRequestInput(
            request_id="r2",
            child_id="c1",
            request_local_date=date(2026, 4, 6),
            start_minute_of_day=10 * 60,
            requested_duration_minutes=30,
            scheduled_minutes_for_date=0,
            remaining_available_minutes=120,
        )
        out = classify_session_request(inp)
        self.assertEqual(out.kind, ClassificationKind.EXCEPTIONAL)
        self.assertTrue(out.route_to_judge)

    def test_fr014_hours_window(self) -> None:
        inp = SessionRequestInput(
            request_id="r3",
            child_id="c1",
            request_local_date=date(2026, 4, 6),
            start_minute_of_day=8 * 60,
            requested_duration_minutes=10,
            scheduled_minutes_for_date=60,
            remaining_available_minutes=60,
        )
        out = classify_session_request(inp)
        self.assertEqual(out.kind, ClassificationKind.EXCEPTIONAL)
        self.assertEqual(ALLOWED_SESSION_START_MINUTE, 9 * 60)
        self.assertEqual(ALLOWED_SESSION_END_MINUTE, 21 * 60)
