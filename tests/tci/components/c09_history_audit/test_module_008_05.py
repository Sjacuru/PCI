"""
FILE: tests/tci/components/c09_history_audit/test_module_008_05.py
MODULE: MODULE-008-05 — Final Decision Logging Contract + Origin Linkage
EPIC: EPIC-008 — Observations & History
RESPONSIBILITY: Unit tests for MODULE-008-05 acceptance criteria
EXPORTS: N/A
DEPENDS_ON: MODULE-008-05
ACCEPTANCE_CRITERIA:
  - [ ] Each final decision record includes decision summary, final actor identity, date, and time (FR-043).
  - [ ] Decision records are cross-referenced to their related request or case (FR-043).
HUMAN_REVIEW: No
"""

from __future__ import annotations

import unittest

from tci.components.c09_history_audit.module_008_05 import (
    log_final_decision_audit,
    list_final_decision_logs_for_child,
    origin_link,
    _reset_final_decision_logs_for_testing,
)


class Test_MODULE_008_05(unittest.TestCase):
    def setUp(self) -> None:
        _reset_final_decision_logs_for_testing()

    def test_fr043_fields(self) -> None:
        r = log_final_decision_audit(
            decision_id="d1",
            decision_summary="Approved extra play time.",
            actor_id="mother-1",
            origin=origin_link(request_id="req-1"),
            child_id="c1",
        )
        self.assertEqual(r.decision_summary, "Approved extra play time.")
        self.assertEqual(r.actor_id, "mother-1")
        self.assertIsNotNone(r.decided_at_utc)

    def test_fr043_origin_request_vs_case(self) -> None:
        log_final_decision_audit(
            decision_id="d2",
            decision_summary="s",
            actor_id="m",
            origin=origin_link(request_id="r2"),
            child_id="c1",
        )
        log_final_decision_audit(
            decision_id="d3",
            decision_summary="s2",
            actor_id="m",
            origin=origin_link(case_id="case-9"),
            child_id="c1",
        )
        rows = list_final_decision_logs_for_child("c1")
        self.assertEqual(len(rows), 2)
        origins = {(r.origin.request_id, r.origin.case_id) for r in rows}
        self.assertIn(("r2", None), origins)
        self.assertIn((None, "case-9"), origins)

    def test_origin_link_rejects_ambiguous(self) -> None:
        with self.assertRaises(ValueError):
            origin_link()
        with self.assertRaises(ValueError):
            origin_link(request_id="a", case_id="b")
