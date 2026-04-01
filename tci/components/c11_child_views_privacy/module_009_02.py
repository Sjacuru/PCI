"""
FILE: tci/components/c11_child_views_privacy/module_009_02.py
MODULE: MODULE-009-02 — Default Privacy Filter (Hide Raw Admin Observations)
EPIC: EPIC-009 — Child Views & Privacy
RESPONSIBILITY: Prevent child users from viewing raw admin observations by default; allow only child observations and final decision summaries per PRD.
EXPORTS: child_can_see_record; RecordKind; HistoryRecordType; FR019_CHILD_VIEW_FILTER_NOTE; FR019_DISPLAY_FILTER_BOUNDARY_NOTE; FR019_CONTENT_FILTER_SCOPE_NOTE; FR019_EFFECTIVE_POLICY_STATUS; fr019_child_authored_display_filter_active; fr019_text_for_child_observation_display
DEPENDS_ON: MODULE-008-01; MODULE-008-02
ACCEPTANCE_CRITERIA:
  - [ ] Child users do not see raw administrative observations in their history view by default (FR-039).
  - [ ] Child users see only child observations (self/peer) and final decision summaries (FR-039).
HUMAN_REVIEW: No — FR-039 `child_can_see_record` + FR-019 display hooks/boundary notes; verified by
  `tests/tci/components/c11_child_views_privacy/test_module_009_02.py`. Lexicon/NLP remains future work.
  Gate cleared 2026-04-01 (see `Plan/PIPELINE.md` module review log).
"""

from __future__ import annotations

from tci.components.c09_history_audit.module_008_01 import HistoryRecordType
from tci.components.c10_observations.module_008_02 import (
    FR019_CONTENT_FILTER_SCOPE_NOTE,
    FR019_EFFECTIVE_POLICY_STATUS,
    fr019_child_authored_display_filter_active,
)

# Alias for call sites that speak in “privacy record kind” terms (same enum as MODULE-008-01).
RecordKind = HistoryRecordType


# FR-039 + FR-019: admin observations hidden from children; child-authored text uses FR-019 display policy.
FR019_CHILD_VIEW_FILTER_NOTE = (
    "FR-039: child view hides admin observations. FR-019 (stakeholder): inadequate language in "
    "child-authored observation text must be blocked from kids' view at display time "
    f"(policy_status={FR019_EFFECTIVE_POLICY_STATUS.value}; "
    f"filter_active={fr019_child_authored_display_filter_active()})."
)

FR019_DISPLAY_FILTER_BOUNDARY_NOTE = (
    "MODULE-009-02: FR-039 — `child_can_see_record` allows child viewers only "
    "`OBSERVATION_CHILD` and `FINAL_DECISION_SUMMARY` among history kinds. "
    "FR-019: inadequate-language filtering for displayed child-authored text is not implemented here "
    "(passthrough); see `FR019_CONTENT_FILTER_SCOPE_NOTE` in MODULE-008-02."
)


def fr019_text_for_child_observation_display(*, raw_text: str) -> str:
    """
    Text shown to a child viewer for a child-authored observation (FR-019).
    Storage remains full raw text in MODULE-008-02; this is the presentation boundary.
    Lexicon / NLP filter is product-owned — until wired, returns input unchanged (call sites must
    still route through this function so filtering can be enforced centrally).
    """
    if not fr019_child_authored_display_filter_active():
        return raw_text
    return raw_text


def child_can_see_record(*, viewer_is_child: bool, record_kind: RecordKind) -> bool:
    """
    FR-039: when ``viewer_is_child`` is True, only child observations and final decision summaries
    are visible; all other kinds (including admin observations) are hidden.
    """
    if not viewer_is_child:
        return True
    if record_kind == RecordKind.OBSERVATION_ADMIN:
        return False
    if record_kind in (RecordKind.OBSERVATION_CHILD, RecordKind.FINAL_DECISION_SUMMARY):
        return True
    return False
