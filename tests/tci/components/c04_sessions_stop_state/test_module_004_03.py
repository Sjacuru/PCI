"""Tests MODULE-004-03 — Administrative stop state (EPIC-004)."""

from __future__ import annotations

import unittest
from datetime import date, datetime, timezone

from tci.components.c04_sessions_stop_state.module_004_01 import SessionRequestInput, classify_session_request
from tci.components.c04_sessions_stop_state.module_004_02 import get_session, start_session
from tci.components.c04_sessions_stop_state.module_004_03 import (
    apply_administrative_stop,
    clear_administrative_stop,
    is_stop_active_for_child,
)


class Test_MODULE_004_03(unittest.TestCase):
    def test_fr045_stop_marks_active_stopped(self) -> None:
        child = "c-stop-2"
        inp = SessionRequestInput(
            request_id="r1",
            child_id=child,
            request_local_date=date(2026, 4, 6),
            start_minute_of_day=12 * 60,
            requested_duration_minutes=10,
            scheduled_minutes_for_date=60,
            remaining_available_minutes=60,
        )
        cl = classify_session_request(inp)
        t = datetime(2026, 4, 6, 12, 0, tzinfo=timezone.utc)
        rec = start_session(
            child_id=child,
            classification=cl,
            start_utc=t,
            administrative_stop_active=False,
            mother_events=[],
        )
        apply_administrative_stop(child)
        self.assertTrue(is_stop_active_for_child(child))
        updated = get_session(rec.session_id)
        assert updated is not None
        self.assertIsNotNone(updated.stop_utc)
        clear_administrative_stop(child)
        self.assertFalse(is_stop_active_for_child(child))
