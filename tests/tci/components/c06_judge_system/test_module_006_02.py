"""
FILE: tests/tci/components/c06_judge_system/test_module_006_02.py
MODULE: MODULE-006-02 — Judge Evaluation Envelope (Recommendation + Optional Proposed Action)
EPIC: EPIC-006 — The Judge System
RESPONSIBILITY: Unit tests for MODULE-006-02 acceptance criteria
EXPORTS: N/A
DEPENDS_ON: MODULE-006-02
ACCEPTANCE_CRITERIA:
  - [ ] Judge evaluation output includes a recommendation and may include a proposed exact action (FR-099).
  - [ ] Each Judge evaluation is stored with timestamp and a reasoning summary (FR-099).
  - [ ] The system supports invoking the Judge for child time requests, exceptional sessions, and admin-submitted cases as described in the PRD (FR-101).
  - [ ] Judge evaluations may include recommendations beyond time adjustments, consistent with PRD scope (FR-101).
HUMAN_REVIEW: No — tests only; source module MODULE-006-02 is `HUMAN_REVIEW: No` (see `Plan/PIPELINE.md`).
"""

from __future__ import annotations

import unittest
from datetime import datetime, timezone

from tci.components.c01_identity_household.module_001_02 import PrimaryRole
from tci.components.c06_judge_system.module_006_02 import (
    FR101_EFFECTIVE_POLICY_STATUS,
    FR101ReasoningTrailPolicyStatus,
    EvaluationType,
    EvaluationRequest,
    build_evaluation_output_contract,
    fr101_extended_reasoning_trail_persisted,
    fr101_mother_only_extended_judge_detail_enabled,
    fr101_may_see_mother_only_judge_detail,
)


class Test_MODULE_006_02(unittest.TestCase):
    def test_fr101_stakeholder_mother_only_extended_detail(self) -> None:
        self.assertIs(
            FR101_EFFECTIVE_POLICY_STATUS,
            FR101ReasoningTrailPolicyStatus.MOTHER_ONLY_EXTENDED_DETAIL,
        )
        self.assertTrue(fr101_mother_only_extended_judge_detail_enabled())
        self.assertTrue(fr101_extended_reasoning_trail_persisted())

    def test_fr101_mother_only_visibility_guard(self) -> None:
        self.assertTrue(fr101_may_see_mother_only_judge_detail(PrimaryRole.MOTHER))
        self.assertFalse(fr101_may_see_mother_only_judge_detail(PrimaryRole.FATHER))
        self.assertFalse(fr101_may_see_mother_only_judge_detail(PrimaryRole.CHILD))

    def test_fr099_recommendation_and_optional_proposed_action(self) -> None:
        req = EvaluationRequest(
            request_id="r1",
            evaluation_type=EvaluationType.CHILD_TIME_REQUEST,
            context_ref="ctx",
        )
        out = build_evaluation_output_contract(
            req,
            recommendation="approve 30m",
            proposed_action={"type": "time", "minutes": 30},
            reasoning_summary="outline for history",
        )
        self.assertEqual(out.recommendation, "approve 30m")
        self.assertEqual(out.proposed_action, {"type": "time", "minutes": 30})
        self.assertEqual(out.reasoning_summary, "outline for history")
        self.assertIsNotNone(out.evaluated_at_utc)
        self.assertEqual(out.evaluated_at_utc.tzinfo, timezone.utc)

    def test_fr099_explicit_evaluated_at_utc(self) -> None:
        fixed = datetime(2026, 3, 1, 10, 0, 0, tzinfo=timezone.utc)
        req = EvaluationRequest("x", EvaluationType.CHILD_TIME_REQUEST, "c")
        out = build_evaluation_output_contract(
            req, recommendation="r", reasoning_summary="s", evaluated_at_utc=fixed
        )
        self.assertEqual(out.evaluated_at_utc, fixed)

    def test_fr101_mother_only_reasoning_detail_optional(self) -> None:
        req = EvaluationRequest("r2", EvaluationType.ADMIN_CASE, "ctx")
        out = build_evaluation_output_contract(
            req,
            recommendation="r",
            reasoning_summary="short",
            mother_only_reasoning_detail="Extended narrative for mother eyes only.",
        )
        self.assertEqual(out.mother_only_reasoning_detail, "Extended narrative for mother eyes only.")

    def test_fr101_evaluation_types_supported(self) -> None:
        for et in (
            EvaluationType.CHILD_TIME_REQUEST,
            EvaluationType.EXCEPTIONAL_SESSION,
            EvaluationType.ADMIN_CASE,
            EvaluationType.BROADER_GOVERNANCE,
        ):
            req = EvaluationRequest("id", et, "c")
            out = build_evaluation_output_contract(req, recommendation="rec", reasoning_summary="sum")
            self.assertEqual(out.request_id, "id")

    def test_fr101_non_time_recommendation_broader_governance(self) -> None:
        """FR-101: recommendations may extend beyond time adjustments (contract allows any string + optional action)."""
        req = EvaluationRequest("bg1", EvaluationType.BROADER_GOVERNANCE, "ctx")
        out = build_evaluation_output_contract(
            req,
            recommendation="Reinforce shared chore rotation before increasing allowance.",
            proposed_action={"type": "household_rule_review", "rule_ids": ("r1",)},
            reasoning_summary="Summary for stakeholders.",
        )
        self.assertNotIn("minute", out.recommendation.lower())
        self.assertEqual(out.proposed_action, {"type": "household_rule_review", "rule_ids": ("r1",)})


if __name__ == "__main__":
    unittest.main()
