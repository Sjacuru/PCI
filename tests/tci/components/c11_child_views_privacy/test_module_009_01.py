"""
FILE: tests/tci/components/c11_child_views_privacy/test_module_009_01.py
MODULE: MODULE-009-01 — Child Status View Contract (Balance/Schedule/Requests/Decision Summaries)
EPIC: EPIC-009 — Child Views & Privacy
RESPONSIBILITY: Unit tests for MODULE-009-01 acceptance criteria
EXPORTS: N/A
DEPENDS_ON: MODULE-009-01
ACCEPTANCE_CRITERIA:
  - [ ] Child view includes only the child’s own time balance, weekly schedule, request list with status, and linked final decision summaries (FR-038).
  - [ ] Display uses HH:MM time and clear, non-jargon language suitable for children (FR-038).
  - [ ] Child view exposes only the child-relevant categories defined by FR-038/FR-039 and no admin-only controls (NFR-003).
  - [ ] Time is displayed in HH:MM consistently across child views (NFR-003).
HUMAN_REVIEW: No
"""

from __future__ import annotations

import re
import unittest
from datetime import date, datetime, timezone

from tci.components.c01_identity_household.module_001_02 import PrimaryRole
from tci.components.c01_identity_household.module_001_03 import upsert_child_profile
from tci.components.c02_scheduling_calendar.module_002_01 import build_weekly_schedule
from tci.components.c02_scheduling_calendar.module_002_02 import activate_weekly_pattern
from tci.components.c05_requests_cases_decisions.module_005_01 import (
    TimeRequestStatus,
    mark_request_status,
    submit_request,
    _reset_time_requests_for_testing,
)
from tci.components.c09_history_audit.module_008_05 import (
    log_final_decision_audit,
    origin_link,
    _reset_final_decision_logs_for_testing,
)
from tci.components.c11_child_views_privacy.module_009_01 import (
    CHILD_VIEW_HELP_COPY,
    build_child_status_view,
)


_HHMM = re.compile(r"^-?\d+:\d{2}$")


class Test_MODULE_009_01(unittest.TestCase):
    def setUp(self) -> None:
        _reset_time_requests_for_testing()
        _reset_final_decision_logs_for_testing()

    def test_fr038_balance_schedule_requests_decisions_hhmm(self) -> None:
        upsert_child_profile(
            child_id="cv_child_1",
            display_name="Test",
            picture_ref=None,
            actor_role=PrimaryRole.MOTHER,
        )
        sched = build_weekly_schedule([(1, 0)] * 7)
        d = date(2026, 4, 8)
        # MODULE-003-01 walks from Monday of the week; schedule must be active from that Monday.
        activate_weekly_pattern(
            child_id="cv_child_1", schedule=sched, effective_from=date(2026, 4, 6)
        )
        submit_request(child_id="cv_child_1", requested_time_hhmm="00:30")
        log_final_decision_audit(
            decision_id="dec_cv1",
            decision_summary="You may play 30 more minutes today.",
            actor_id="mother-1",
            origin=origin_link(request_id="r1"),
            child_id="cv_child_1",
            at=datetime(2026, 4, 8, 15, 0, tzinfo=timezone.utc),
        )

        view = build_child_status_view(
            child_id="cv_child_1",
            as_of_date=d,
            consumed_minutes_by_date={d: 30},
        )

        self.assertEqual(view.child_id, "cv_child_1")
        self.assertIsNotNone(view.balance)
        assert view.balance is not None
        for field in (view.balance.allowed_hhmm, view.balance.consumed_hhmm, view.balance.remaining_hhmm):
            self.assertRegex(field, _HHMM, msg=f"NFR-003 HH:MM: {field!r}")

        self.assertTrue(view.schedule_lines)
        self.assertTrue(any("Monday" in line for line in view.schedule_lines))

        self.assertEqual(len(view.time_requests), 1)
        self.assertEqual(view.time_requests[0].requested_hhmm, "00:30")
        self.assertEqual(view.time_requests[0].status_plain, "Waiting for review")

        self.assertEqual(len(view.decision_summaries), 1)
        self.assertIn("30", view.decision_summaries[0].summary_plain)

    def test_fr038_plain_language_statuses(self) -> None:
        upsert_child_profile(
            child_id="cv_child_2",
            display_name="T2",
            picture_ref=None,
            actor_role=PrimaryRole.FATHER,
        )
        sched = build_weekly_schedule([(0, 30)] * 7)
        d = date(2026, 5, 1)
        activate_weekly_pattern(child_id="cv_child_2", schedule=sched, effective_from=d)
        tr = submit_request(child_id="cv_child_2", requested_time_hhmm="00:10")
        mark_request_status(tr.request_id, TimeRequestStatus.AWAITING_FINAL_DECISION)
        view = build_child_status_view(
            child_id="cv_child_2",
            as_of_date=d,
            consumed_minutes_by_date={d: 0},
        )
        self.assertEqual(view.time_requests[0].status_plain, "Waiting for a final answer")

        decided = mark_request_status(tr.request_id, TimeRequestStatus.DECIDED)
        view2 = build_child_status_view(
            child_id="cv_child_2",
            as_of_date=d,
            consumed_minutes_by_date={d: 0},
            closed_requests_for_child=(decided,),
        )
        self.assertEqual(len(view2.time_requests), 1)
        self.assertEqual(view2.time_requests[0].status_plain, "Closed")

    def test_nfr003_help_copy_no_admin_surface(self) -> None:
        self.assertIn("hours and minutes", CHILD_VIEW_HELP_COPY.lower())
        self.assertNotIn("admin", CHILD_VIEW_HELP_COPY.lower())
