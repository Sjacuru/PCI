"""
FILE: tests/tci/components/c05_requests_cases_decisions/test_module_005_04.py
MODULE: MODULE-005-04 — Final Decision Recording + Manual Escalation Control
EPIC: EPIC-005 — Child Time Requests & Case Management
RESPONSIBILITY: Unit tests for MODULE-005-04 acceptance criteria
EXPORTS: N/A
DEPENDS_ON: MODULE-005-04
ACCEPTANCE_CRITERIA:
  - [ ] Final decision records include state (approved/denied/modified), final actor identity, decision summary, and timestamp (FR-037).
  - [ ] The decision record is linked to the originating request or case (FR-037).
  - [ ] Denying a time request records a final denial without automatically creating a case (FR-118).
  - [ ] Escalation to a case occurs only when an admin initiates it, and the created case is linked to the original request (FR-118).
HUMAN_REVIEW: No
"""

from __future__ import annotations

import unittest

import tci.components.c06_judge_system.module_006_03 as m006_03
from tci.components.c05_requests_cases_decisions import module_005_01, module_005_02, module_005_03
from tci.components.c05_requests_cases_decisions.module_005_02 import trigger_judge_for_time_request, _reset_judge_linkages_for_testing
from tci.components.c05_requests_cases_decisions.module_005_04 import (
    FinalDecisionState,
    escalate_denied_request,
    record_decision,
)
from tci.components.c09_history_audit.module_008_01 import HistoryRecordType
from tci.components.c09_history_audit.module_008_05 import list_final_decision_logs_for_child, _reset_final_decision_logs_for_testing
from tci.components.c09_history_audit.module_008_06 import build_admin_child_history, _reset_admin_history_indexes_for_testing


def _clear_stores() -> None:
    module_005_01._reset_time_requests_for_testing()
    _reset_judge_linkages_for_testing()
    module_005_03._reset_cases_for_testing()
    m006_03._store.clear()
    _reset_final_decision_logs_for_testing()
    _reset_admin_history_indexes_for_testing()


class Test_MODULE_005_04(unittest.TestCase):
    def setUp(self) -> None:
        _clear_stores()

    def test_fr037_decision_fields_and_audit_link(self) -> None:
        tr = module_005_01.submit_request(child_id="c1", requested_time_hhmm="00:30")
        trigger_judge_for_time_request(tr.request_id)
        d = record_decision(
            target_kind="time_request",
            target_id=tr.request_id,
            state=FinalDecisionState.APPROVED,
            actor_id="mother-1",
            summary="Approved 30 minutes.",
        )
        self.assertEqual(d.state, FinalDecisionState.APPROVED)
        self.assertEqual(d.actor_id, "mother-1")
        self.assertTrue(d.summary)
        self.assertIsNotNone(d.decided_at_utc)
        logs = list_final_decision_logs_for_child("c1")
        self.assertEqual(len(logs), 1)
        self.assertEqual(logs[0].origin.request_id, tr.request_id)

    def test_fr017_blocks_decision_without_judge(self) -> None:
        tr = module_005_01.submit_request(child_id="c1", requested_time_hhmm="00:10")
        with self.assertRaises(ValueError):
            record_decision(
                target_kind="time_request",
                target_id=tr.request_id,
                state=FinalDecisionState.DENIED,
                actor_id="mother-1",
                summary="No",
            )

    def test_fr118_deny_does_not_create_case(self) -> None:
        tr = module_005_01.submit_request(child_id="c1", requested_time_hhmm="00:05")
        trigger_judge_for_time_request(tr.request_id)
        record_decision(
            target_kind="time_request",
            target_id=tr.request_id,
            state=FinalDecisionState.DENIED,
            actor_id="mother-1",
            summary="Denied",
        )
        self.assertEqual(len(module_005_03._cases), 0)

    def test_fr118_escalation_links_request(self) -> None:
        tr = module_005_01.submit_request(child_id="c1", requested_time_hhmm="00:05")
        esc = escalate_denied_request(
            request_id=tr.request_id,
            admin_actor_id="father-1",
            case_summary="Escalate for review",
        )
        self.assertEqual(len(esc.references), 1)
        self.assertEqual(esc.references[0].record_type, HistoryRecordType.TIME_REQUEST)
        self.assertEqual(esc.references[0].record_ref, tr.request_id)

    def test_end_to_end_history_sorted(self) -> None:
        tr = module_005_01.submit_request(child_id="c9", requested_time_hhmm="00:40")
        module_005_02.trigger_judge_for_time_request(tr.request_id, recommendation="ok")
        record_decision(
            target_kind="time_request",
            target_id=tr.request_id,
            state=FinalDecisionState.MODIFIED,
            actor_id="mother-1",
            summary="Granted 20m instead.",
        )
        rows = build_admin_child_history(child_id="c9")
        self.assertTrue(len(rows) >= 2)
        ts = [r.sort_timestamp_utc for r in rows]
        self.assertEqual(ts, sorted(ts))
