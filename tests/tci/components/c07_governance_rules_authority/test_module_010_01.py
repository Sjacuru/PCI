"""
FILE: tests/tci/components/c07_governance_rules_authority/test_module_010_01.py
MODULE: MODULE-010-01 — Household Rules Registry + Retrieval Contract
EPIC: EPIC-010 — Rules, Decisions & Parent Authority
RESPONSIBILITY: Unit tests for MODULE-010-01 acceptance criteria
EXPORTS: N/A
DEPENDS_ON: MODULE-010-01
ACCEPTANCE_CRITERIA:
  - [ ] The system supports household rules in the format described by the PRD (FR-031).
  - [ ] Rules are available for use by decision flows that depend on them (FR-031).
  - [ ] Rules can be organized by severity as described in the PRD (FR-032).
  - [ ] Severity organization is reflected when rules are reviewed and applied in decision context (FR-032).
  - [ ] The system supports reward and penalty rules as described in the PRD (FR-033).
  - [ ] Stored rule definitions are retrievable for review in household governance workflows (FR-033).
HUMAN_REVIEW: No
"""

import unittest

from tci.components.c07_governance_rules_authority.module_010_01 import (
    HouseholdRule,
    RuleKind,
    RuleSeverity,
    query_rules,
    register_household_rule,
    rule,
    _reset_rules_registry_for_testing,
)


class Test_MODULE_010_01(unittest.TestCase):
    def tearDown(self) -> None:
        _reset_rules_registry_for_testing()

    def test_fr031_natural_language_rules_retrievable(self) -> None:
        a = register_household_rule(
            household_id="h1",
            text="Extra screen time after chores are done.",
            severity=RuleSeverity.MEDIUM,
            kind=RuleKind.REWARD,
        )
        self.assertIsInstance(a, HouseholdRule)
        self.assertEqual(rule, HouseholdRule)
        rows = query_rules("h1")
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0].text, "Extra screen time after chores are done.")

    def test_fr032_severity_ordering_in_query(self) -> None:
        register_household_rule(
            household_id="h2", text="high", severity=RuleSeverity.HIGH, kind=RuleKind.PENALTY
        )
        register_household_rule(
            household_id="h2", text="low", severity=RuleSeverity.LOW, kind=RuleKind.REWARD
        )
        register_household_rule(
            household_id="h2", text="med", severity=RuleSeverity.MEDIUM, kind=RuleKind.REWARD
        )
        ordered = [r.text for r in query_rules("h2")]
        self.assertEqual(ordered, ["low", "med", "high"])

    def test_fr032_fr033_filter_by_severity_and_kind(self) -> None:
        register_household_rule(
            household_id="h3", text="penalty", severity=RuleSeverity.HIGH, kind=RuleKind.PENALTY
        )
        register_household_rule(
            household_id="h3", text="reward", severity=RuleSeverity.LOW, kind=RuleKind.REWARD
        )
        penalties = query_rules("h3", kind=RuleKind.PENALTY)
        self.assertEqual(len(penalties), 1)
        self.assertEqual(penalties[0].text, "penalty")
        lows = query_rules("h3", severity=RuleSeverity.LOW)
        self.assertEqual(len(lows), 1)
        self.assertEqual(lows[0].text, "reward")


if __name__ == "__main__":
    unittest.main()
