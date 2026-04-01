"""
FILE: tests/tci/components/c09_history_audit/test_module_008_04.py
MODULE: MODULE-008-04 — Time Change Logging Contract
EPIC: EPIC-008 — Observations & History
RESPONSIBILITY: Unit tests for MODULE-008-04 acceptance criteria
EXPORTS: N/A
DEPENDS_ON: MODULE-008-04
ACCEPTANCE_CRITERIA:
  - [ ] Each time adjustment record includes affected child, changed amount (HH:MM), actor identity, reason, date, and time (FR-042).
  - [ ] Automatic session consumption logs are distinguishable from manual adjustments (FR-042).
HUMAN_REVIEW: No
"""

from __future__ import annotations

import unittest

from tci.components.c09_history_audit.module_008_04 import (
    TimeChangeKind,
    list_time_changes_for_child,
    time_change_event,
    _reset_time_change_logs_for_testing,
)


class Test_MODULE_008_04(unittest.TestCase):
    def setUp(self) -> None:
        _reset_time_change_logs_for_testing()

    def test_fr042_manual_fields(self) -> None:
        r = time_change_event(
            child_id="c1",
            amount_hhmm="00:30",
            actor_id="m1",
            reason="bonus",
            change_kind=TimeChangeKind.MANUAL_ADJUSTMENT,
        )
        self.assertEqual(r.child_id, "c1")
        self.assertEqual(r.amount_hhmm, "00:30")
        self.assertEqual(r.actor_id, "m1")
        self.assertEqual(r.reason, "bonus")
        self.assertIsNotNone(r.recorded_at_utc)

    def test_fr042_manual_vs_consumption(self) -> None:
        time_change_event(
            child_id="c1",
            amount_hhmm="00:10",
            actor_id="sys",
            reason="session",
            change_kind=TimeChangeKind.SESSION_CONSUMPTION,
            link_to_origin="sess-1",
        )
        time_change_event(
            child_id="c1",
            amount_hhmm="01:00",
            actor_id="m1",
            reason="manual correction",
            change_kind=TimeChangeKind.MANUAL_ADJUSTMENT,
        )
        rows = list_time_changes_for_child("c1")
        kinds = {x.change_kind for x in rows}
        self.assertEqual(kinds, {TimeChangeKind.MANUAL_ADJUSTMENT, TimeChangeKind.SESSION_CONSUMPTION})
