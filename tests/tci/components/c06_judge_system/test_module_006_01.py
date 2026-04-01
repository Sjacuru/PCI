"""
FILE: tests/tci/components/c06_judge_system/test_module_006_01.py
MODULE: MODULE-006-01 — Judge Input Assembly Contract (Seven Data Categories)
EPIC: EPIC-006 — The Judge System
RESPONSIBILITY: Unit tests for MODULE-006-01 acceptance criteria
EXPORTS: N/A
DEPENDS_ON: MODULE-006-01
ACCEPTANCE_CRITERIA:
  - [ ] The Judge can access the data categories required for evaluation as defined in the PRD (FR-098).
  - [ ] The Judge can reference those categories when producing an evaluation summary for a request/case (FR-098).
  - [ ] Judge evaluation can reference each of the seven data categories listed in the PRD (FR-029).
  - [ ] Judge access to these categories is read-only for evaluation purposes (FR-029).
HUMAN_REVIEW: No
"""

import unittest
from types import MappingProxyType

from tci.components.c06_judge_system.module_006_01 import (
    JudgeDataCategory,
    JudgeEvaluationContext,
    assemble_judge_evaluation_context,
    category_by_key,
    evaluation_context,
)
from tci.components.c06_judge_system.module_006_02 import EvaluationRequest, EvaluationType
from tci.components.c07_governance_rules_authority.module_010_01 import (
    RuleKind,
    RuleSeverity,
    register_household_rule,
    _reset_rules_registry_for_testing,
)


class Test_MODULE_006_01(unittest.TestCase):
    def tearDown(self) -> None:
        _reset_rules_registry_for_testing()

    def test_fr029_fr098_seven_categories_present_and_read_only_views(self) -> None:
        register_household_rule(
            household_id="h9",
            text="Be kind online.",
            severity=RuleSeverity.MEDIUM,
            kind=RuleKind.REWARD,
        )
        req = EvaluationRequest(
            request_id="req-1",
            evaluation_type=EvaluationType.CHILD_TIME_REQUEST,
            context_ref="ctx-1",
        )
        schedules = MappingProxyType({"child": "weekly"})
        balances = MappingProxyType({"remaining_minutes": 20})
        observations = MappingProxyType({"latest": "none"})
        decisions = MappingProxyType({"last": "approved"})
        identities = MappingProxyType({"roles": ("mother",)})
        commands = MappingProxyType({"last": "query"})

        ctx = assemble_judge_evaluation_context(
            req,
            household_id="h9",
            schedules=schedules,
            time_balances=balances,
            observations=observations,
            prior_decisions=decisions,
            user_identities=identities,
            command_history=commands,
        )
        self.assertIsInstance(ctx, JudgeEvaluationContext)
        self.assertIs(evaluation_context, JudgeEvaluationContext)
        self.assertEqual(ctx.evaluation_request.request_id, "req-1")
        by_cat = category_by_key(ctx)
        self.assertEqual(len(by_cat), 7)
        expected = {
            JudgeDataCategory.SCHEDULES,
            JudgeDataCategory.TIME_BALANCES,
            JudgeDataCategory.OBSERVATIONS,
            JudgeDataCategory.PRIOR_DECISIONS,
            JudgeDataCategory.FAMILY_RULES,
            JudgeDataCategory.USER_IDENTITIES,
            JudgeDataCategory.COMMAND_HISTORY,
        }
        self.assertEqual(set(by_cat.keys()), expected)
        rules_payload = by_cat[JudgeDataCategory.FAMILY_RULES]
        self.assertEqual(len(rules_payload["rules"]), 1)
        self.assertEqual(rules_payload["rules"][0]["text"], "Be kind online.")


if __name__ == "__main__":
    unittest.main()
