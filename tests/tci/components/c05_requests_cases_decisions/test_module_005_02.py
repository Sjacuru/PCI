"""
FILE: tests/tci/components/c05_requests_cases_decisions/test_module_005_02.py
MODULE: MODULE-005-02 — Judge Evaluation Trigger + Linkage (Requests/Cases)
EPIC: EPIC-005 — Child Time Requests & Case Management
RESPONSIBILITY: Unit tests for MODULE-005-02 acceptance criteria
EXPORTS: N/A
DEPENDS_ON: MODULE-005-02
ACCEPTANCE_CRITERIA:
  - [ ] A submitted time request generates a Judge evaluation entry with timestamp and reasoning (FR-017).
  - [ ] A final approve/reject/modify decision is recorded after the Judge evaluation exists (FR-017).
  - [ ] A Judge evaluation may contain a recommendation only or a recommendation plus a proposed exact action with parameters (FR-030).
  - [ ] Proposed exact actions do not execute until mother approval is recorded (execution gating is defined by FR-100) (FR-030).
HUMAN_REVIEW: No
"""

from __future__ import annotations

import unittest

import tci.components.c06_judge_system.module_006_03 as m006_03
from tci.components.c05_requests_cases_decisions import module_005_01
from tci.components.c05_requests_cases_decisions.module_005_02 import (
    judge_evaluation_recorded_for_origin,
    trigger_judge_for_time_request,
    _reset_judge_linkages_for_testing,
)
from tci.components.c09_history_audit.module_008_06 import _reset_admin_history_indexes_for_testing


def _clear_stores() -> None:
    module_005_01._reset_time_requests_for_testing()
    _reset_judge_linkages_for_testing()
    m006_03._store.clear()
    _reset_admin_history_indexes_for_testing()


class Test_MODULE_005_02(unittest.TestCase):
    def setUp(self) -> None:
        _clear_stores()

    def test_fr017_generates_eval_with_reasoning(self) -> None:
        tr = module_005_01.submit_request(child_id="c1", requested_time_hhmm="00:45")
        link = trigger_judge_for_time_request(tr.request_id, recommendation="Allow 45m.")
        self.assertTrue(judge_evaluation_recorded_for_origin(tr.request_id))
        s = m006_03.get_summary(link.summary_id)
        self.assertIsNotNone(s)
        assert s is not None
        self.assertTrue(s.reasoning_outline)
        self.assertEqual(s.link_to_request_or_case, tr.request_id)

    def test_fr030_recommendation_only_or_with_proposed_action(self) -> None:
        tr = module_005_01.submit_request(child_id="c1", requested_time_hhmm="00:20")
        link_a = trigger_judge_for_time_request(tr.request_id, recommendation="Yes")
        sa = m006_03.get_summary(link_a.summary_id)
        self.assertIsNotNone(sa)
        assert sa is not None
        self.assertIsNone(sa.proposed_action)

        tr2 = module_005_01.submit_request(child_id="c1", requested_time_hhmm="00:20")
        link_b = trigger_judge_for_time_request(
            tr2.request_id,
            recommendation="Adjust ledger",
            proposed_action={"type": "time", "delta_hhmm": "00:10"},
        )
        sb = m006_03.get_summary(link_b.summary_id)
        self.assertIsNotNone(sb)
        assert sb is not None
        self.assertEqual(sb.proposed_action, {"type": "time", "delta_hhmm": "00:10"})
        # FR-030 / FR-100: execution is out of scope here; linkage + summary only.
