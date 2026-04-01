"""
FILE: tests/tci/components/c09_history_audit/test_module_008_06.py
MODULE: MODULE-008-06 — Admin Child History View Contract (Across Record Types)
EPIC: EPIC-008 — Observations & History
RESPONSIBILITY: Unit tests for MODULE-008-06 acceptance criteria
EXPORTS: N/A
DEPENDS_ON: MODULE-008-06
ACCEPTANCE_CRITERIA:
  - [ ] An admin can view the four record types for a selected child in one history view (FR-044).
  - [ ] The history view is sorted by timestamp (FR-044).
HUMAN_REVIEW: No
"""

from __future__ import annotations

import unittest
from datetime import datetime, timezone, timedelta

from tci.components.c09_history_audit.module_008_01 import HistoryRecordType
from tci.components.c09_history_audit.module_008_04 import TimeChangeKind, time_change_event, _reset_time_change_logs_for_testing
from tci.components.c09_history_audit.module_008_05 import log_final_decision_audit, origin_link, _reset_final_decision_logs_for_testing
from tci.components.c09_history_audit.module_008_06 import (
    build_admin_child_history,
    ingest_observation_for_admin_history,
    register_judge_summary_for_admin_history,
    _reset_admin_history_indexes_for_testing,
)
from tci.components.c10_observations.module_008_02 import (
    ObservationClassification,
    create_observation,
)


class Test_MODULE_008_06(unittest.TestCase):
    def setUp(self) -> None:
        _reset_time_change_logs_for_testing()
        _reset_final_decision_logs_for_testing()
        _reset_admin_history_indexes_for_testing()

    def test_fr044_four_kinds_merged_and_sorted(self) -> None:
        base = datetime(2026, 4, 1, 12, 0, 0, tzinfo=timezone.utc)
        time_change_event(
            child_id="ch1",
            amount_hhmm="00:15",
            actor_id="sys",
            reason="consumption",
            change_kind=TimeChangeKind.SESSION_CONSUMPTION,
            at=base + timedelta(hours=1),
        )
        obs = create_observation(
            actor_id="a1",
            actor_kind="admin",
            subject_child_id="ch1",
            text="Good focus today.",
            classification=ObservationClassification.POSITIVE,
            at=base + timedelta(hours=2),
        )
        ingest_observation_for_admin_history(obs)
        register_judge_summary_for_admin_history(
            child_id="ch1",
            sort_timestamp_utc=base + timedelta(hours=3),
            summary_id="sum-1",
            headline="Recommend approve",
        )
        log_final_decision_audit(
            decision_id="dec-1",
            decision_summary="Approved",
            actor_id="m1",
            origin=origin_link(request_id="r1"),
            child_id="ch1",
            at=base + timedelta(hours=4),
        )

        rows = build_admin_child_history(child_id="ch1")
        kinds = [r.record_type for r in rows]
        self.assertIn(HistoryRecordType.TIME_CHANGE, kinds)
        self.assertIn(HistoryRecordType.OBSERVATION_ADMIN, kinds)
        self.assertIn(HistoryRecordType.JUDGE_SUMMARY, kinds)
        self.assertIn(HistoryRecordType.FINAL_DECISION_SUMMARY, kinds)
        self.assertEqual(len(rows), 4)
        ts = [r.sort_timestamp_utc for r in rows]
        self.assertEqual(ts, sorted(ts))
