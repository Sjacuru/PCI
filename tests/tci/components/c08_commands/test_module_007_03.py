"""
FILE: tests/tci/components/c08_commands/test_module_007_03.py
MODULE: MODULE-007-03 — Clarification Contract (Unsupported/Ambiguous)
EPIC: EPIC-007 — Voice & Direct Command Interface
RESPONSIBILITY: Unit tests for MODULE-007-03 acceptance criteria
EXPORTS: N/A
DEPENDS_ON: MODULE-007-03
ACCEPTANCE_CRITERIA:
  - [ ] When a voice command cannot be mapped to a supported action or is ambiguous, no state-changing action is recorded (FR-026).
  - [ ] The system returns a clarification request with options for the mother to choose from (FR-026).
HUMAN_REVIEW: No
"""

import unittest

from tci.components.c08_commands.module_007_02 import CommandType, route_command
from tci.components.c08_commands.module_007_03 import (
    ClarificationRequest,
    InterpretationResult,
    clarification_request,
    interpretation_result,
    resolve_clarification_need,
)


class Test_MODULE_007_03(unittest.TestCase):
    def test_fr026_ambiguous_blocks_execution_and_returns_options(self) -> None:
        rr = route_command(CommandType.INFORMATION_QUERY, 0.5)
        inter, clar = resolve_clarification_need(rr, understood_summary="unclear")
        self.assertIsInstance(inter, InterpretationResult)
        self.assertIsInstance(clar, ClarificationRequest)
        self.assertFalse(inter.allows_state_changing_execution)
        assert clar is not None
        self.assertGreater(len(clar.options), 0)
        self.assertIs(interpretation_result, InterpretationResult)
        self.assertIs(clarification_request, ClarificationRequest)

    def test_fr026_clear_route_allows_execution_no_clarification(self) -> None:
        rr = route_command(CommandType.INFORMATION_QUERY, 0.96)
        inter, clar = resolve_clarification_need(rr, understood_summary="time left query")
        self.assertTrue(inter.allows_state_changing_execution)
        self.assertIsNone(clar)


if __name__ == "__main__":
    unittest.main()
