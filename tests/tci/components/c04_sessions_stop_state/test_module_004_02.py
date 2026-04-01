"""Tests MODULE-004-02 — Session lifecycle (EPIC-004)."""

from __future__ import annotations

import unittest
from datetime import date, datetime, timezone

from tci.components.c04_sessions_stop_state.module_004_01 import (
    ClassificationKind,
    ClassificationResult,
    SessionRequestInput,
    classify_session_request,
)
from tci.components.c04_sessions_stop_state.module_004_02 import start_session
from tci.components.c04_sessions_stop_state.module_004_03 import (
    apply_administrative_stop,
    clear_administrative_stop,
)
from tci.components.c07_governance_rules_authority.module_010_02 import record_mother_approval


class Test_MODULE_004_02(unittest.TestCase):
    def test_fr014_normal_start(self) -> None:
        inp = SessionRequestInput(
            request_id="r1",
            child_id="c1",
            request_local_date=date(2026, 4, 6),
            start_minute_of_day=12 * 60,
            requested_duration_minutes=20,
            scheduled_minutes_for_date=100,
            remaining_available_minutes=80,
        )
        cl = classify_session_request(inp)
        t = datetime(2026, 4, 6, 12, 0, tzinfo=timezone.utc)
        rec = start_session(
            child_id="c1",
            classification=cl,
            start_utc=t,
            administrative_stop_active=False,
            mother_events=[],
        )
        self.assertIsNone(rec.stop_utc)

    def test_fr015_exceptional_blocked_without_mother(self) -> None:
        ex = ClassificationResult(
            kind=ClassificationKind.EXCEPTIONAL,
            auto_approval_id=None,
            auto_approval_at_utc=None,
            route_to_judge=True,
            reasons=("x",),
        )
        t = datetime(2026, 4, 6, 12, 0, tzinfo=timezone.utc)
        with self.assertRaises(PermissionError):
            start_session(
                child_id="c1",
                classification=ex,
                start_utc=t,
                administrative_stop_active=False,
                mother_events=[],
                exceptional_action_id="act-ex",
            )

    def test_fr015_exceptional_with_mother_approval(self) -> None:
        ex = ClassificationResult(
            kind=ClassificationKind.EXCEPTIONAL,
            auto_approval_id=None,
            auto_approval_at_utc=None,
            route_to_judge=True,
            reasons=("x",),
        )
        ev = record_mother_approval("act-ex2", "m1", True)
        t = datetime(2026, 4, 6, 12, 0, tzinfo=timezone.utc)
        rec = start_session(
            child_id="c1",
            classification=ex,
            start_utc=t,
            administrative_stop_active=False,
            mother_events=[ev],
            exceptional_action_id="act-ex2",
        )
        self.assertTrue(rec.session_id)

    def test_fr045_blocked_under_stop(self) -> None:
        apply_administrative_stop("c-stop")
        inp = SessionRequestInput(
            request_id="r9",
            child_id="c-stop",
            request_local_date=date(2026, 4, 6),
            start_minute_of_day=12 * 60,
            requested_duration_minutes=10,
            scheduled_minutes_for_date=60,
            remaining_available_minutes=60,
        )
        cl = classify_session_request(inp)
        t = datetime(2026, 4, 6, 12, 0, tzinfo=timezone.utc)
        with self.assertRaises(PermissionError):
            start_session(
                child_id="c-stop",
                classification=cl,
                start_utc=t,
                administrative_stop_active=True,
                mother_events=[],
            )
        clear_administrative_stop("c-stop")
