"""
FILE: tests/tci/components/c07_governance_rules_authority/test_module_010_03.py
MODULE: MODULE-010-03 — Low-Risk Auto-Execution Eligibility Contract
EPIC: EPIC-010 — Rules, Decisions & Parent Authority
RESPONSIBILITY: Unit tests for MODULE-010-03 acceptance criteria
EXPORTS: N/A
DEPENDS_ON: MODULE-010-03
ACCEPTANCE_CRITERIA:
  - [ ] Low-risk actions that align with configured household rules execute without requiring a mother approval event (FR-036).
  - [ ] Executed low-risk actions are logged with timestamp and actor for audit (FR-036).
HUMAN_REVIEW: No
"""

import unittest

from tci.components.c07_governance_rules_authority.module_010_01 import (
    RuleKind,
    RuleSeverity,
    register_household_rule,
    _reset_rules_registry_for_testing,
)
from tci.components.c07_governance_rules_authority.module_010_03 import (
    CandidateAction,
    evaluate_low_risk_auto_execution,
    list_low_risk_auto_execution_audits,
    candidate_action,
    _reset_low_risk_auto_audit_for_testing,
)


class Test_MODULE_010_03(unittest.TestCase):
    def tearDown(self) -> None:
        _reset_rules_registry_for_testing()
        _reset_low_risk_auto_audit_for_testing()

    def test_fr036_eligible_low_severity_rules_no_mother_gate(self) -> None:
        r = register_household_rule(
            household_id="hh",
            text="Bonus five minutes when calm at dinner.",
            severity=RuleSeverity.LOW,
            kind=RuleKind.REWARD,
        )
        act = CandidateAction(
            action_id="a1",
            actor_id="father-1",
            summary="Grant bonus minutes",
            matched_rule_ids=(r.rule_id,),
        )
        self.assertIs(candidate_action, CandidateAction)
        ok, audit = evaluate_low_risk_auto_execution(act, household_id="hh")
        self.assertTrue(ok)
        self.assertIsNotNone(audit)
        assert audit is not None
        self.assertEqual(audit.actor_id, "father-1")
        self.assertEqual(len(list_low_risk_auto_execution_audits()), 1)

    def test_fr036_rejects_high_severity_or_unknown_rule(self) -> None:
        r = register_household_rule(
            household_id="hh2",
            text="Serious consequence",
            severity=RuleSeverity.HIGH,
            kind=RuleKind.PENALTY,
        )
        act = CandidateAction(
            action_id="a2",
            actor_id="mother-1",
            summary="Apply consequence",
            matched_rule_ids=(r.rule_id,),
        )
        ok, audit = evaluate_low_risk_auto_execution(act, household_id="hh2")
        self.assertFalse(ok)
        self.assertIsNone(audit)

        ok2, audit2 = evaluate_low_risk_auto_execution(
            CandidateAction("x", "u", "s", ("missing",)),
            household_id="hh2",
        )
        self.assertFalse(ok2)
        self.assertIsNone(audit2)


if __name__ == "__main__":
    unittest.main()
