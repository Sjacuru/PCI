"""
FILE: tests/tci/components/c08_commands/test_module_007_01.py
MODULE: MODULE-007-01 — Command Intake Envelope (Voice + Direct)
EPIC: EPIC-007 — Voice & Direct Command Interface
RESPONSIBILITY: Unit tests for MODULE-007-01 acceptance criteria
EXPORTS: N/A
DEPENDS_ON: MODULE-007-01
ACCEPTANCE_CRITERIA:
  - [ ] The system provides a voice input interface, transcribes audio, and processes the transcription to match supported actions/queries (FR-024).
  - [ ] The system routes the command to the appropriate supported handler when matched (FR-024).
  - [ ] Supported commands can be submitted as direct system input (text or form) (FR-025).
  - [ ] Direct input follows the same business rules as the corresponding voice command action (FR-025).
HUMAN_REVIEW: No
"""

import unittest

from tci.components.c08_commands.module_007_01 import (
    intake_direct_command,
    intake_voice_command,
    process_command_intake,
)
from tci.components.c08_commands.module_007_02 import CommandType, ROUTE_CONFIDENCE_THRESHOLD
from tci.components.c09_history_audit.module_008_03 import CommandInputMode, list_command_logs
from tci.components.c09_history_audit.module_008_03 import _reset_command_logs_for_testing


class Test_MODULE_007_01(unittest.TestCase):
    def tearDown(self) -> None:
        _reset_command_logs_for_testing()

    def test_fr024_fr025_voice_and_direct_same_envelope_shape(self) -> None:
        v = intake_voice_command(actor_id="m1", transcript="how much time is left")
        d = intake_direct_command(actor_id="m1", text="how much time is left")
        self.assertEqual(v.normalized_text, d.normalized_text)
        self.assertEqual(v.input_mode, CommandInputMode.VOICE)
        self.assertEqual(d.input_mode, CommandInputMode.DIRECT)

    def test_fr024_routes_when_confident(self) -> None:
        env, rr = process_command_intake(
            actor_id="m1",
            input_mode=CommandInputMode.VOICE,
            normalized_text="add ten minutes",
            interpreted_command_type=CommandType.TIME_ADJUSTMENT,
            routing_confidence=ROUTE_CONFIDENCE_THRESHOLD,
        )
        self.assertEqual(env.normalized_text, "add ten minutes")
        self.assertFalse(rr.ambiguous)
        self.assertIsNotNone(rr.handler_key)
        logs = list_command_logs()
        self.assertEqual(len(logs), 1)
        self.assertEqual(logs[0].outcome_state, "routed_to_handler")

    def test_fr025_clarification_path_logged(self) -> None:
        _, rr = process_command_intake(
            actor_id="m1",
            input_mode=CommandInputMode.DIRECT,
            normalized_text="mumble",
            interpreted_command_type=None,
            routing_confidence=0.5,
        )
        self.assertTrue(rr.ambiguous)
        self.assertEqual(list_command_logs()[0].outcome_state, "clarification_required")


if __name__ == "__main__":
    unittest.main()
