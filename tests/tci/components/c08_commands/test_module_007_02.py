"""
FILE: tests/tci/components/c08_commands/test_module_007_02.py
MODULE: MODULE-007-02 — Supported Command Type Mapping + Routing Contract
EPIC: EPIC-007 — Voice & Direct Command Interface
RESPONSIBILITY: Unit tests for MODULE-007-02 acceptance criteria
EXPORTS: N/A
DEPENDS_ON: MODULE-007-02
ACCEPTANCE_CRITERIA:
  - [ ] All six command types can be invoked via voice or direct input (FR-103).
  - [ ] Ambiguous commands return clarification options rather than executing (FR-103).
HUMAN_REVIEW: No — source module cleared 2026-04-01 (`Plan/PIPELINE.md`).
"""

from __future__ import annotations

import unittest

from tci.components.c08_commands.module_007_02 import (
    CommandType,
    ROUTE_CONFIDENCE_THRESHOLD,
    all_command_types,
    route_command,
)


class Test_MODULE_007_02(unittest.TestCase):
    def test_fr103_six_types_exist(self) -> None:
        self.assertEqual(len(all_command_types()), 6)

    def test_fr103_clarification_when_low_confidence(self) -> None:
        r = route_command(CommandType.TIME_ADJUSTMENT, ROUTE_CONFIDENCE_THRESHOLD - 0.01)
        self.assertTrue(r.ambiguous)
        self.assertIsNone(r.handler_key)
        self.assertIsNone(r.command_type)
        self.assertGreater(len(r.clarification_options), 0)

    def test_fr103_clarification_when_command_type_unknown(self) -> None:
        r = route_command(None, 1.0)
        self.assertTrue(r.ambiguous)
        self.assertIsNone(r.handler_key)

    def test_fr103_clarification_lists_exactly_six_supported_labels(self) -> None:
        r = route_command(None, 1.0)
        self.assertEqual(
            frozenset(r.clarification_options),
            frozenset(ct.value for ct in CommandType),
        )
        self.assertEqual(len(r.clarification_options), 6)

    def test_fr103_routes_when_confident(self) -> None:
        r = route_command(CommandType.TIME_ADJUSTMENT, ROUTE_CONFIDENCE_THRESHOLD)
        self.assertFalse(r.ambiguous)
        self.assertIsNotNone(r.handler_key)
        self.assertEqual(r.command_type, CommandType.TIME_ADJUSTMENT)

    def test_fr103_each_type_routes_at_threshold(self) -> None:
        for ct in all_command_types():
            with self.subTest(command_type=ct):
                r = route_command(ct, ROUTE_CONFIDENCE_THRESHOLD)
                self.assertFalse(r.ambiguous)
                self.assertEqual(r.command_type, ct)
                self.assertIsNotNone(r.handler_key)


if __name__ == "__main__":
    unittest.main()
