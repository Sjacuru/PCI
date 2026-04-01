"""
FILE: tests/tci/components/c06_judge_system/test_module_006_03.py
MODULE: MODULE-006-03 — Judge Summary Storage + Linkage Contract
EPIC: EPIC-006 — The Judge System
RESPONSIBILITY: Unit tests for MODULE-006-03 acceptance criteria
EXPORTS: N/A
DEPENDS_ON: MODULE-006-03
ACCEPTANCE_CRITERIA:
  - [ ] Each Judge evaluation stores a summary with timestamp, recommendation, proposed action (if any), and reasoning outline (FR-034).
  - [ ] The stored summary is linked to the related request or case (FR-034).
HUMAN_REVIEW: No — source module MODULE-006-03 is `HUMAN_REVIEW: No` (see `Plan/PIPELINE.md`).
"""

from __future__ import annotations

import unittest

from tci.components.c06_judge_system.module_006_02 import (
    EvaluationRequest,
    EvaluationType,
    build_evaluation_output_contract,
)
from tci.components.c06_judge_system.module_006_03 import (
    FR101_REASONING_TRAIL_NOTE,
    get_summary,
    persist_summary,
    _reset_judge_summaries_for_testing,
)


class Test_MODULE_006_03(unittest.TestCase):
    def tearDown(self) -> None:
        _reset_judge_summaries_for_testing()

    def test_fr034_fields_and_linkage(self) -> None:
        self.assertIn("FR-034", FR101_REASONING_TRAIL_NOTE)
        self.assertIn("FR-101", FR101_REASONING_TRAIL_NOTE)
        req = EvaluationRequest("req", EvaluationType.ADMIN_CASE, "ctx")
        out = build_evaluation_output_contract(
            req,
            recommendation="rec",
            proposed_action=None,
            reasoning_summary="outline",
        )
        s = persist_summary(out, "case-42")
        self.assertEqual(s.link_to_request_or_case, "case-42")
        self.assertEqual(s.recommendation, "rec")
        self.assertEqual(s.reasoning_outline, "outline")
        self.assertIsNone(s.mother_only_reasoning_detail)
        self.assertIsNotNone(s.timestamp_utc)
        self.assertIsNotNone(get_summary(s.summary_id))

    def test_fr034_proposed_action_persisted_when_present(self) -> None:
        req = EvaluationRequest("r3", EvaluationType.CHILD_TIME_REQUEST, "ctx")
        out = build_evaluation_output_contract(
            req,
            recommendation="add time",
            proposed_action={"minutes": 15, "type": "time"},
            reasoning_summary="because",
        )
        s = persist_summary(out, "tr-1")
        self.assertEqual(s.proposed_action, {"minutes": 15, "type": "time"})

    def test_fr101_mother_only_detail_persisted(self) -> None:
        req = EvaluationRequest("req2", EvaluationType.CHILD_TIME_REQUEST, "ctx")
        out = build_evaluation_output_contract(
            req,
            recommendation="rec",
            reasoning_summary="outline",
            mother_only_reasoning_detail="Extended narrative for mother only.",
        )
        s = persist_summary(out, "req-99")
        self.assertEqual(s.mother_only_reasoning_detail, "Extended narrative for mother only.")
        loaded = get_summary(s.summary_id)
        self.assertIsNotNone(loaded)
        assert loaded is not None
        self.assertEqual(loaded.mother_only_reasoning_detail, "Extended narrative for mother only.")

    def test_get_summary_unknown_returns_none(self) -> None:
        self.assertIsNone(get_summary("sum_nonexistent"))


if __name__ == "__main__":
    unittest.main()
