"""
FILE: tests/tci/components/c05_requests_cases_decisions/test_module_005_01.py
MODULE: MODULE-005-01 — Child Time Request Intake + Admin Review Queue Contract
EPIC: EPIC-005 — Child Time Requests & Case Management
RESPONSIBILITY: Unit tests for MODULE-005-01 acceptance criteria
EXPORTS: N/A
DEPENDS_ON: MODULE-005-01
ACCEPTANCE_CRITERIA:
  - [ ] A child can submit a request associated with their own profile (FR-016).
  - [ ] The request appears in an admin review queue with timestamp, child identity, and requested time amount in HH:MM (FR-016).
HUMAN_REVIEW: No
"""

from __future__ import annotations

import unittest
from datetime import datetime, timezone

from tci.components.c05_requests_cases_decisions.module_005_01 import (
    TimeRequestStatus,
    list_admin_review_queue,
    submit_request,
    _reset_time_requests_for_testing,
)


class Test_MODULE_005_01(unittest.TestCase):
    def setUp(self) -> None:
        _reset_time_requests_for_testing()

    def test_fr016_submit_and_queue_shape(self) -> None:
        ts = datetime(2026, 4, 1, 9, 30, tzinfo=timezone.utc)
        r = submit_request(
            child_id="child-42",
            requested_time_hhmm="01:15",
            submitted_at=ts,
        )
        self.assertEqual(r.child_id, "child-42")
        self.assertEqual(r.requested_hhmm, "01:15")
        self.assertEqual(r.submitted_at_utc, ts)
        self.assertEqual(r.status, TimeRequestStatus.SUBMITTED)

        q = list_admin_review_queue()
        self.assertEqual(len(q), 1)
        self.assertEqual(q[0].request_id, r.request_id)
