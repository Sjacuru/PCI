"""
FILE: tests/tci/components/c11_child_views_privacy/test_module_009_03.py
MODULE: MODULE-009-03 — Optional Visibility Configuration Contract (Deferred Capability)
EPIC: EPIC-009 — Child Views & Privacy
RESPONSIBILITY: Unit tests for MODULE-009-03 acceptance criteria
EXPORTS: N/A
DEPENDS_ON: MODULE-009-03
ACCEPTANCE_CRITERIA:
  - [ ] An admin can change a visibility setting affecting whether specified observation-related records are visible to child users (FR-040).
  - [ ] If the setting is not implemented for v1, the default behavior remains role-based visibility per FR-039 (FR-040).
HUMAN_REVIEW: No
"""

import unittest

from tci.components.c09_history_audit.module_008_01 import HistoryRecordType
from tci.components.c11_child_views_privacy.module_009_02 import child_can_see_record
from tci.components.c11_child_views_privacy.module_009_03 import (
    ObservationVisibilityMode,
    admin_set_observation_visibility_preference,
    child_record_visible_with_configuration,
    get_visibility_configuration,
    _reset_visibility_preference_for_testing,
)


class Test_MODULE_009_03(unittest.TestCase):
    def tearDown(self) -> None:
        _reset_visibility_preference_for_testing()

    def test_default_configuration_is_fr039_effective(self) -> None:
        cfg = get_visibility_configuration()
        self.assertEqual(cfg.requested, ObservationVisibilityMode.V1_ROLE_BASED_FR039)
        self.assertEqual(cfg.effective, ObservationVisibilityMode.V1_ROLE_BASED_FR039)

    def test_admin_can_set_extended_preference_effective_stays_fr039(self) -> None:
        result = admin_set_observation_visibility_preference(
            ObservationVisibilityMode.EXTENDED_OBSERVATION_VISIBILITY_DEFERRED
        )
        self.assertEqual(
            result.requested,
            ObservationVisibilityMode.EXTENDED_OBSERVATION_VISIBILITY_DEFERRED,
        )
        self.assertEqual(result.effective, ObservationVisibilityMode.V1_ROLE_BASED_FR039)
        stored = get_visibility_configuration()
        self.assertEqual(
            stored.requested,
            ObservationVisibilityMode.EXTENDED_OBSERVATION_VISIBILITY_DEFERRED,
        )
        self.assertEqual(stored.effective, ObservationVisibilityMode.V1_ROLE_BASED_FR039)

    def test_child_record_visible_matches_module_009_02(self) -> None:
        for kind in (
            HistoryRecordType.OBSERVATION_ADMIN,
            HistoryRecordType.OBSERVATION_CHILD,
            HistoryRecordType.FINAL_DECISION_SUMMARY,
            HistoryRecordType.CASE,
            HistoryRecordType.JUDGE_SUMMARY,
            HistoryRecordType.TIME_REQUEST,
            HistoryRecordType.COMMAND,
            HistoryRecordType.TIME_CHANGE,
        ):
            for viewer_is_child in (True, False):
                with self.subTest(kind=kind, viewer_is_child=viewer_is_child):
                    self.assertEqual(
                        child_record_visible_with_configuration(
                            viewer_is_child=viewer_is_child,
                            record_kind=kind,
                        ),
                        child_can_see_record(
                            viewer_is_child=viewer_is_child,
                            record_kind=kind,
                        ),
                    )


if __name__ == "__main__":
    unittest.main()
