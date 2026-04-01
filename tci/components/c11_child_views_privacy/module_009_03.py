"""
FILE: tci/components/c11_child_views_privacy/module_009_03.py
MODULE: MODULE-009-03 — Optional Visibility Configuration Contract (Deferred Capability)
EPIC: EPIC-009 — Child Views & Privacy
RESPONSIBILITY: Define the configuration setting contract that could alter child visibility of observation-related records, without changing default v1 behavior unless explicitly enabled.
EXPORTS: ObservationVisibilityMode; VisibilityConfigurationResult; get_visibility_configuration; admin_set_observation_visibility_preference; child_record_visible_with_configuration
DEPENDS_ON: MODULE-009-02
ACCEPTANCE_CRITERIA:
  - [ ] An admin can change a visibility setting affecting whether specified observation-related records are visible to child users (FR-040).
  - [ ] If the setting is not implemented for v1, the default behavior remains role-based visibility per FR-039 (FR-040).
HUMAN_REVIEW: No
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum

from tci.components.c09_history_audit.module_008_01 import HistoryRecordType
from tci.components.c11_child_views_privacy.module_009_02 import child_can_see_record


class ObservationVisibilityMode(str, Enum):
    """Admin-selectable modes; only the first is behavior-active in v1 (FR-040 second bullet)."""

    V1_ROLE_BASED_FR039 = "v1_role_based_fr039"
    EXTENDED_OBSERVATION_VISIBILITY_DEFERRED = "extended_observation_visibility_deferred"


@dataclass(frozen=True)
class VisibilityConfigurationResult:
    requested: ObservationVisibilityMode
    effective: ObservationVisibilityMode
    explanation: str


_admin_requested_mode: ObservationVisibilityMode = ObservationVisibilityMode.V1_ROLE_BASED_FR039


def get_visibility_configuration() -> VisibilityConfigurationResult:
    return VisibilityConfigurationResult(
        requested=_admin_requested_mode,
        effective=ObservationVisibilityMode.V1_ROLE_BASED_FR039,
        explanation=(
            "FR-040: v1 effective visibility is always FR-039 role-based defaults (MODULE-009-02). "
            "Non-default preferences are stored for future implementation."
        ),
    )


def admin_set_observation_visibility_preference(mode: ObservationVisibilityMode) -> VisibilityConfigurationResult:
    """
    FR-040: record admin intent. Extended modes do not change runtime predicates until implemented.
    """
    global _admin_requested_mode
    _admin_requested_mode = mode
    if mode == ObservationVisibilityMode.V1_ROLE_BASED_FR039:
        return VisibilityConfigurationResult(
            requested=mode,
            effective=ObservationVisibilityMode.V1_ROLE_BASED_FR039,
            explanation="Using FR-039 defaults via MODULE-009-02.",
        )
    return VisibilityConfigurationResult(
        requested=mode,
        effective=ObservationVisibilityMode.V1_ROLE_BASED_FR039,
        explanation=(
            "Preference recorded; child-visible observation rules remain FR-039 defaults until "
            "extended observation visibility is implemented."
        ),
    )


def child_record_visible_with_configuration(
    *,
    viewer_is_child: bool,
    record_kind: HistoryRecordType,
) -> bool:
    """Single entry point that applies MODULE-009-02 with v1 configuration (FR-040 / FR-039)."""
    _ = get_visibility_configuration()
    return child_can_see_record(viewer_is_child=viewer_is_child, record_kind=record_kind)


def _reset_visibility_preference_for_testing() -> None:
    global _admin_requested_mode
    _admin_requested_mode = ObservationVisibilityMode.V1_ROLE_BASED_FR039
