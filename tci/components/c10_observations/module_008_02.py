"""
FILE: tci/components/c10_observations/module_008_02.py
MODULE: MODULE-008-02 — Observation Logging Contract (Admin + Child; Free Text; Positive/Negative)
EPIC: EPIC-008 — Observations & History
RESPONSIBILITY: Create observation records for admin (linked to a child) and for child self/peer, with free-text and positive/negative classification, and required audit fields.
EXPORTS: ObservationRecord; ObservationClassification; create_observation; observation_history_record_type; FR019_DISPLAY_FILTER_NOTE; FR019_CONTENT_FILTER_SCOPE_NOTE; FR019DisplayTimePolicyStatus; FR019_EFFECTIVE_POLICY_STATUS; fr019_child_authored_display_filter_active; fr019_stores_raw_child_text
DEPENDS_ON: MODULE-008-01
ACCEPTANCE_CRITERIA:
  - [ ] An admin can create an observation linked to one child and save it (FR-018).
  - [ ] The observation includes text content, actor identity, date, and time (FR-018).
  - [ ] A child can save an observation about themselves or another child in the household (FR-019).
  - [ ] Child observations appear immediately in system history; heavy content may be filtered at display time per the PRD placeholder policy (FR-019).
  - [ ] Observation entries accept arbitrary text input (FR-020).
  - [ ] Saved observation text is persisted and retrievable in history (FR-020).
  - [ ] An observation can be stored with a positive or negative classification (FR-021).
  - [ ] Both positive and negative observations appear in child history views for admins (FR-021).
HUMAN_REVIEW: No — FR-018..FR-021 observation contract and FR-019 scope note (`FR019_CONTENT_FILTER_SCOPE_NOTE`,
  raw storage, display hook owned by MODULE-009-02) are encoded here; verified by
  `tests/tci/components/c10_observations/test_module_008_02.py`. Lexicon/NLP remains future integration work.
  Gate formally cleared 2026-04-01 (see `Plan/PIPELINE.md` module review log).
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from enum import Enum
from typing import Literal
from uuid import uuid4

from tci.components.c09_history_audit.module_008_01 import (
    HistoryRecordType,
    history_kind_for_observation_actor,
)


class ObservationClassification(str, Enum):
    POSITIVE = "positive"
    NEGATIVE = "negative"


class FR019DisplayTimePolicyStatus(str, Enum):
    """
    FR-019: display-time handling of child-authored observation text shown to children.
    CHILD_VIEW_INADEQUATE_LANGUAGE_FILTERED = inadequate language must not appear in kids' view
    (raw text remains stored; MODULE-009-02 applies presentation rules).
    """

    PENDING_STAKEHOLDER_DECISION = "pending_stakeholder_decision"
    CHILD_VIEW_INADEQUATE_LANGUAGE_FILTERED = "child_view_inadequate_language_filtered"


FR019_EFFECTIVE_POLICY_STATUS = (
    FR019DisplayTimePolicyStatus.CHILD_VIEW_INADEQUATE_LANGUAGE_FILTERED
)


def fr019_child_authored_display_filter_active() -> bool:
    """True when child-facing observation display must apply FR-019 language policy (not on write)."""
    return (
        FR019_EFFECTIVE_POLICY_STATUS
        == FR019DisplayTimePolicyStatus.CHILD_VIEW_INADEQUATE_LANGUAGE_FILTERED
    )


def fr019_stores_raw_child_text() -> bool:
    """Observations persist verbatim text; filtering applies only at child-view display (FR-019)."""
    return True


ActorKind = Literal["admin", "child"]


@dataclass(frozen=True)
class ObservationRecord:
    observation_id: str
    actor_id: str
    actor_kind: ActorKind
    subject_child_id: str
    text: str
    classification: ObservationClassification
    recorded_at_utc: datetime


# FR-019: stakeholder decision — inadequate language is prevented in the kids' view at display time; storage is raw.
FR019_DISPLAY_FILTER_NOTE = (
    "FR-019 (stakeholder): child-facing views must not show inadequate language in child-authored "
    "observation text; raw text remains stored (see fr019_stores_raw_child_text). "
    f"policy_status={FR019_EFFECTIVE_POLICY_STATUS.value}; "
    f"child-view filter gate active={fr019_child_authored_display_filter_active()}."
)

# Implementation boundary (do not treat as a resolved NLP product): no lexicon/list filter runs on write.
FR019_CONTENT_FILTER_SCOPE_NOTE = (
    "FR-019: MODULE-008-02 persists verbatim `text` on create (no write-side moderation). "
    "Lexicon or NLP-based filtering for inadequate language is not implemented here; "
    "MODULE-009-02 owns the child-view presentation hook (currently passthrough until wired)."
)


def observation_history_record_type(record: ObservationRecord) -> HistoryRecordType:
    """Resolve MODULE-008-01 taxonomy for an observation (used by history + MODULE-009-02)."""
    return history_kind_for_observation_actor(record.actor_kind)


def create_observation(
    *,
    actor_id: str,
    actor_kind: ActorKind,
    subject_child_id: str,
    text: str,
    classification: ObservationClassification,
    at: datetime | None = None,
) -> ObservationRecord:
    return ObservationRecord(
        observation_id=str(uuid4()),
        actor_id=actor_id,
        actor_kind=actor_kind,
        subject_child_id=subject_child_id,
        text=text,
        classification=classification,
        recorded_at_utc=at or datetime.now(timezone.utc),
    )
