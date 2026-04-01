"""
FILE: tests/tci/components/c05_requests_cases_decisions/test_module_005_03.py
MODULE: MODULE-005-03 — Case Construction + Submission Contract (Admin)
EPIC: EPIC-005 — Child Time Requests & Case Management
RESPONSIBILITY: Unit tests for MODULE-005-03 acceptance criteria
EXPORTS: N/A
DEPENDS_ON: MODULE-005-03
ACCEPTANCE_CRITERIA:
  - [ ] An admin can create a case that references relevant household information and submit it for Judge evaluation (FR-023).
  - [ ] The case supports situations beyond time adjustments, such as rule interpretation or conflict resolution (FR-023).
  - [ ] A case evaluation can result in recommendations not limited to adding/removing time (FR-028).
  - [ ] The evaluation output is stored with timestamp and is reviewable by the mother (FR-028).
HUMAN_REVIEW: No
"""

from __future__ import annotations

import unittest

import tci.components.c06_judge_system.module_006_03 as m006_03
from tci.components.c05_requests_cases_decisions import module_005_01
from tci.components.c05_requests_cases_decisions.module_005_02 import (
    judge_evaluation_recorded_for_origin,
    trigger_judge_for_case,
    _reset_judge_linkages_for_testing,
)
from tci.components.c05_requests_cases_decisions.module_005_03 import (
    CaseReference,
    CaseStatus,
    create_case,
    submit_case,
    _reset_cases_for_testing,
)
from tci.components.c09_history_audit.module_008_01 import HistoryRecordType
from tci.components.c09_history_audit.module_008_06 import _reset_admin_history_indexes_for_testing


def _clear_stores() -> None:
    module_005_01._reset_time_requests_for_testing()
    _reset_judge_linkages_for_testing()
    _reset_cases_for_testing()
    m006_03._store.clear()
    _reset_admin_history_indexes_for_testing()


class Test_MODULE_005_03(unittest.TestCase):
    def setUp(self) -> None:
        _clear_stores()

    def test_fr023_create_and_submit_triggers_judge(self) -> None:
        case = create_case(
            references=(
                CaseReference(HistoryRecordType.OBSERVATION_ADMIN, "obs-1"),
            ),
            summary_text="Rule interpretation: bedtime exception",
            created_by_actor_id="father-1",
            primary_child_id="c1",
        )
        self.assertEqual(case.status, CaseStatus.DRAFT)
        link = submit_case(case.case_id)
        self.assertTrue(judge_evaluation_recorded_for_origin(case.case_id))
        s = m006_03.get_summary(link.summary_id)
        self.assertIsNotNone(s)
        assert s is not None
        self.assertEqual(s.link_to_request_or_case, case.case_id)

    def test_fr028_broader_recommendation_text(self) -> None:
        case = create_case(
            references=(),
            summary_text="Conflict between two household rules",
            created_by_actor_id="mother-1",
            primary_child_id="c2",
        )
        link = trigger_judge_for_case(
            case.case_id,
            recommendation="Mediate via weekly family meeting; no time change required.",
            reasoning_summary="Governance recommendation beyond time arithmetic.",
        )
        s = m006_03.get_summary(link.summary_id)
        self.assertIsNotNone(s)
        assert s is not None
        self.assertIn("meeting", s.recommendation.lower())
