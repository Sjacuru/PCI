"""
FILE: tests/tci/components/c08_commands/test_module_007_04.py
MODULE: MODULE-007-04 — Intent Confirmation Contract (High-Impact vs Low-Risk)
EPIC: EPIC-007 — Voice & Direct Command Interface
RESPONSIBILITY: Unit tests for MODULE-007-04 acceptance criteria
EXPORTS: N/A
DEPENDS_ON: MODULE-007-04
ACCEPTANCE_CRITERIA:
  - [ ] The system returns an interpretation response describing what was understood prior to finalizing any high-impact action (FR-027).
  - [ ] For low-risk commands, the system may proceed but still logs the interpretation (FR-027).
HUMAN_REVIEW: No
"""

import unittest

from tci.components.c08_commands.module_007_02 import CommandType, route_command
from tci.components.c08_commands.module_007_04 import build_intent_confirmation
from tci.components.c09_history_audit.module_008_03 import CommandInputMode, list_command_logs
from tci.components.c09_history_audit.module_008_03 import _reset_command_logs_for_testing


class Test_MODULE_007_04(unittest.TestCase):
    def tearDown(self) -> None:
        _reset_command_logs_for_testing()

    def test_fr027_high_impact_requires_confirmation_surface(self) -> None:
        rr = route_command(CommandType.TIME_ADJUSTMENT, 0.96)
        view = build_intent_confirmation(
            route=rr,
            interpretation_plain="Increase remaining play time by 10 minutes",
            actor_id="m1",
            input_mode=CommandInputMode.VOICE,
        )
        self.assertIn("10 minutes", view.interpretation_plain)
        self.assertTrue(view.requires_explicit_confirmation_before_finalize)
        self.assertFalse(view.may_proceed_without_additional_confirmation)
        self.assertEqual(len(list_command_logs()), 0)

    def test_fr027_low_risk_may_proceed_and_logs(self) -> None:
        rr = route_command(CommandType.INFORMATION_QUERY, 0.96)
        view = build_intent_confirmation(
            route=rr,
            interpretation_plain="Ask how much time remains",
            actor_id="m1",
            input_mode=CommandInputMode.DIRECT,
        )
        self.assertFalse(view.requires_explicit_confirmation_before_finalize)
        self.assertTrue(view.may_proceed_without_additional_confirmation)
        logs = list_command_logs()
        self.assertEqual(len(logs), 1)
        self.assertEqual(logs[0].outcome_state, "low_risk_interpretation_acknowledged")


if __name__ == "__main__":
    unittest.main()
