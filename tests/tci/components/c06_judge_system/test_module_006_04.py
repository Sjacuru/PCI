"""
FILE: tests/tci/components/c06_judge_system/test_module_006_04.py
MODULE: MODULE-006-04 — No-Autonomous-Execution Guard (Mother Approval Required)
EPIC: EPIC-006 — The Judge System
RESPONSIBILITY: Unit tests for MODULE-006-04 acceptance criteria
EXPORTS: N/A
DEPENDS_ON: MODULE-006-04
ACCEPTANCE_CRITERIA:
  - [ ] A Judge-proposed action does not execute until an explicit mother approval event is recorded (FR-100).
  - [ ] The mother can reject or modify the Judge’s proposal before recording a final decision (FR-100).
HUMAN_REVIEW: No — tests only; source module MODULE-006-04 is `HUMAN_REVIEW: No` (see `Plan/PIPELINE.md`).
"""

from __future__ import annotations

import unittest
from datetime import datetime, timezone

from tci.components.c06_judge_system.module_006_02 import (
    EvaluationRequest,
    EvaluationType,
    build_evaluation_output_contract,
)
from tci.components.c06_judge_system.module_006_04 import ExecutionDecision, judge_proposal_executable
from tci.components.c07_governance_rules_authority.module_010_02 import (
    ActionImpact,
    ProposedAction,
    Role,
    record_mother_approval,
)


def _prop(aid: str, impact: ActionImpact = ActionImpact.HIGH_IMPACT) -> ProposedAction:
    return ProposedAction(
        action_id=aid,
        impact=impact,
        summary="judge proposal",
        proposed_by_role=Role.MOTHER,
    )


class Test_MODULE_006_04(unittest.TestCase):
    def test_fr100_blocked_without_mother(self) -> None:
        req = EvaluationRequest("r", EvaluationType.ADMIN_CASE, "c")
        ev = build_evaluation_output_contract(req, recommendation="x", proposed_action={"a": 1})
        d = judge_proposal_executable(ev, _prop("act-1"), [])
        self.assertFalse(d.executable)
        self.assertIn("no mother approval", d.reason)

    def test_fr100_allowed_after_mother_approval(self) -> None:
        req = EvaluationRequest("r", EvaluationType.ADMIN_CASE, "c")
        ev = build_evaluation_output_contract(req, recommendation="x")
        d = judge_proposal_executable(
            ev,
            _prop("act-2"),
            [record_mother_approval("act-2", "m1", True)],
        )
        self.assertTrue(d.executable)
        self.assertIsInstance(d, ExecutionDecision)

    def test_fr100_low_risk_still_requires_mother(self) -> None:
        req = EvaluationRequest("r", EvaluationType.ADMIN_CASE, "c")
        ev = build_evaluation_output_contract(req, recommendation="x")
        d0 = judge_proposal_executable(ev, _prop("act-low", ActionImpact.LOW_RISK), [])
        self.assertFalse(d0.executable)
        d1 = judge_proposal_executable(
            ev,
            _prop("act-low", ActionImpact.LOW_RISK),
            [record_mother_approval("act-low", "m1", True)],
        )
        self.assertTrue(d1.executable)

    def test_fr100_mother_rejects_blocks_execution(self) -> None:
        req = EvaluationRequest("r", EvaluationType.CHILD_TIME_REQUEST, "c")
        ev = build_evaluation_output_contract(req, recommendation="grant time", reasoning_summary="s")
        d = judge_proposal_executable(
            ev,
            _prop("act-reject"),
            [record_mother_approval("act-reject", "m1", False)],
        )
        self.assertFalse(d.executable)
        self.assertIn("rejected", d.reason.lower())

    def test_fr100_mother_latest_decision_revokes_after_approval(self) -> None:
        req = EvaluationRequest("r", EvaluationType.EXCEPTIONAL_SESSION, "c")
        ev = build_evaluation_output_contract(req, recommendation="session", reasoning_summary="s")
        t0 = datetime(2026, 6, 1, 10, 0, 0, tzinfo=timezone.utc)
        t1 = datetime(2026, 6, 1, 11, 0, 0, tzinfo=timezone.utc)
        approve = record_mother_approval("act-rev", "m1", True, at=t0)
        deny = record_mother_approval("act-rev", "m1", False, at=t1)
        d = judge_proposal_executable(ev, _prop("act-rev"), [approve, deny])
        self.assertFalse(d.executable)
        self.assertIn("rejected", d.reason.lower())


if __name__ == "__main__":
    unittest.main()
