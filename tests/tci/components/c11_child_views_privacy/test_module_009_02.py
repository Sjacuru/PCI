"""
FILE: tests/tci/components/c11_child_views_privacy/test_module_009_02.py
MODULE: MODULE-009-02 — Default Privacy Filter (Hide Raw Admin Observations)
EPIC: EPIC-009 — Child Views & Privacy
RESPONSIBILITY: Unit tests for MODULE-009-02 acceptance criteria
EXPORTS: N/A
DEPENDS_ON: MODULE-009-02
ACCEPTANCE_CRITERIA:
  - [ ] Child users do not see raw administrative observations in their history view by default (FR-039).
  - [ ] Child users see only child observations (self/peer) and final decision summaries (FR-039).
HUMAN_REVIEW: No — source module MODULE-009-02 is `HUMAN_REVIEW: No` (see `Plan/PIPELINE.md`).
"""

from __future__ import annotations

import unittest

from tci.components.c09_history_audit.module_008_01 import HistoryRecordType
from tci.components.c10_observations.module_008_02 import FR019DisplayTimePolicyStatus
from tci.components.c11_child_views_privacy.module_009_02 import (
    FR019_CHILD_VIEW_FILTER_NOTE,
    FR019_CONTENT_FILTER_SCOPE_NOTE,
    FR019_DISPLAY_FILTER_BOUNDARY_NOTE,
    FR019_EFFECTIVE_POLICY_STATUS,
    RecordKind,
    child_can_see_record,
    fr019_child_authored_display_filter_active,
    fr019_text_for_child_observation_display,
)


class Test_MODULE_009_02(unittest.TestCase):
    def test_fr039_hides_admin_obs_child_viewer(self) -> None:
        self.assertFalse(
            child_can_see_record(
                viewer_is_child=True,
                record_kind=RecordKind.OBSERVATION_ADMIN,
            )
        )

    def test_fr039_allows_child_obs_and_decision_summary(self) -> None:
        self.assertTrue(
            child_can_see_record(
                viewer_is_child=True,
                record_kind=RecordKind.OBSERVATION_CHILD,
            )
        )
        self.assertTrue(
            child_can_see_record(
                viewer_is_child=True,
                record_kind=RecordKind.FINAL_DECISION_SUMMARY,
            )
        )

    def test_fr039_child_hidden_for_other_history_kinds(self) -> None:
        for kind in (
            RecordKind.CASE,
            RecordKind.JUDGE_SUMMARY,
            RecordKind.TIME_REQUEST,
            RecordKind.COMMAND,
            RecordKind.TIME_CHANGE,
        ):
            with self.subTest(kind=kind):
                self.assertFalse(
                    child_can_see_record(viewer_is_child=True, record_kind=kind),
                    msg="FR-039: only OBSERVATION_CHILD and FINAL_DECISION_SUMMARY for child viewers",
                )

    def test_fr039_non_child_sees_all_kinds(self) -> None:
        for kind in HistoryRecordType:
            with self.subTest(kind=kind):
                self.assertTrue(
                    child_can_see_record(viewer_is_child=False, record_kind=kind),
                )

    def test_fr019_note_present(self) -> None:
        self.assertIn("FR-019", FR019_CHILD_VIEW_FILTER_NOTE)
        self.assertIn(FR019_EFFECTIVE_POLICY_STATUS.value, FR019_CHILD_VIEW_FILTER_NOTE)
        self.assertTrue(fr019_child_authored_display_filter_active())
        self.assertIs(
            FR019_EFFECTIVE_POLICY_STATUS,
            FR019DisplayTimePolicyStatus.CHILD_VIEW_INADEQUATE_LANGUAGE_FILTERED,
        )

    def test_fr019_boundary_notes_document_deferred_lexicon(self) -> None:
        self.assertIn("MODULE-008-02", FR019_DISPLAY_FILTER_BOUNDARY_NOTE)
        self.assertIn("passthrough", FR019_DISPLAY_FILTER_BOUNDARY_NOTE.lower())
        self.assertIn("MODULE-008-02", FR019_CONTENT_FILTER_SCOPE_NOTE)

    def test_fr019_child_observation_display_hook(self) -> None:
        raw = "any stored text"
        self.assertEqual(fr019_text_for_child_observation_display(raw_text=raw), raw)

    def test_record_kind_is_module_008_01_taxonomy(self) -> None:
        self.assertIs(RecordKind, HistoryRecordType)


if __name__ == "__main__":
    unittest.main()
