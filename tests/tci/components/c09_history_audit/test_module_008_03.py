"""
FILE: tests/tci/components/c09_history_audit/test_module_008_03.py
MODULE: MODULE-008-03 — Command History Logging Contract
EPIC: EPIC-008 — Observations & History
RESPONSIBILITY: Unit tests for MODULE-008-03 acceptance criteria
EXPORTS: N/A
DEPENDS_ON: MODULE-008-03
ACCEPTANCE_CRITERIA:
  - [ ] Each submitted command generates a history entry containing actor, input mode, timestamp, interpreted intent, and resulting outcome state (FR-041).
  - [ ] Commands submitted via voice and direct input are both logged (FR-041).
HUMAN_REVIEW: No
"""

from __future__ import annotations

import unittest

from tci.components.c09_history_audit.module_008_03 import (
    CommandInputMode,
    log_command_submission,
    list_command_logs,
    _reset_command_logs_for_testing,
)


class Test_MODULE_008_03(unittest.TestCase):
    def setUp(self) -> None:
        _reset_command_logs_for_testing()

    def test_fr041_fields_present(self) -> None:
        r = log_command_submission(
            actor_id="u1",
            input_mode=CommandInputMode.DIRECT,
            interpreted_intent="add_time",
            outcome_state="pending_confirmation",
        )
        self.assertEqual(r.actor_id, "u1")
        self.assertEqual(r.input_mode, CommandInputMode.DIRECT)
        self.assertTrue(r.interpreted_intent)
        self.assertTrue(r.outcome_state)
        self.assertIsNotNone(r.submitted_at_utc)

    def test_fr041_voice_and_direct(self) -> None:
        log_command_submission(
            actor_id="a",
            input_mode=CommandInputMode.VOICE,
            interpreted_intent="query_balance",
            outcome_state="completed",
        )
        log_command_submission(
            actor_id="a",
            input_mode=CommandInputMode.DIRECT,
            interpreted_intent="query_balance",
            outcome_state="completed",
        )
        modes = {x.input_mode for x in list_command_logs()}
        self.assertEqual(modes, {CommandInputMode.VOICE, CommandInputMode.DIRECT})
