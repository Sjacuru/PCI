"""
FILE: tests/tci/components/c09_history_audit/test_module_008_01.py
MODULE: MODULE-008-01 — Record Type Taxonomy Contract
EPIC: EPIC-008 — Observations & History
"""

from __future__ import annotations

import unittest

from tci.components.c09_history_audit.module_008_01 import (
    HistoryRecordType,
    history_kind_for_observation_actor,
)


class Test_MODULE_008_01(unittest.TestCase):
    def test_fr022_distinct_kinds(self) -> None:
        kinds = {m.value for m in HistoryRecordType}
        self.assertIn("observation_admin", kinds)
        self.assertIn("observation_child", kinds)
        self.assertIn("case", kinds)
        self.assertIn("judge_summary", kinds)
        self.assertIn("final_decision_summary", kinds)
        self.assertIn("time_request", kinds)
        self.assertIn("command", kinds)
        self.assertIn("time_change", kinds)

    def test_observation_actor_mapping(self) -> None:
        self.assertEqual(
            history_kind_for_observation_actor("admin"),
            HistoryRecordType.OBSERVATION_ADMIN,
        )
        self.assertEqual(
            history_kind_for_observation_actor("child"),
            HistoryRecordType.OBSERVATION_CHILD,
        )
