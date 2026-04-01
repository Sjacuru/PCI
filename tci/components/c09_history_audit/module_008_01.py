"""
FILE: tci/components/c09_history_audit/module_008_01.py
MODULE: MODULE-008-01 — Record Type Taxonomy Contract
EPIC: EPIC-008 — Observations & History
RESPONSIBILITY: Define distinct history record kinds (FR-022) and map observation actors to the correct kind for MODULE-008-02 / MODULE-009-02.
EXPORTS: HistoryRecordType; history_kind_for_observation_actor
DEPENDS_ON: None
ACCEPTANCE_CRITERIA:
  - [ ] The system persists each record type distinctly (observations, cases, Judge summaries, final decisions) (FR-022).
  - [ ] Each record identifies its type when viewed in history (FR-022).
HUMAN_REVIEW: No
"""

from __future__ import annotations

from enum import Enum
from typing import Literal

ObservationActorKind = Literal["admin", "child"]


class HistoryRecordType(str, Enum):
    """Canonical history taxonomy (FR-022). Observation sub-kinds support admin vs child (MODULE-008-02 / MODULE-009-02)."""

    OBSERVATION_ADMIN = "observation_admin"
    OBSERVATION_CHILD = "observation_child"
    CASE = "case"
    JUDGE_SUMMARY = "judge_summary"
    FINAL_DECISION_SUMMARY = "final_decision_summary"
    TIME_REQUEST = "time_request"
    # Distinct persisted log streams (FR-041 / FR-042); admin child history (FR-044) merges a subset via MODULE-008-06.
    COMMAND = "command"
    TIME_CHANGE = "time_change"


def history_kind_for_observation_actor(actor_kind: ObservationActorKind) -> HistoryRecordType:
    """Map MODULE-008-02 actor_kind to MODULE-008-01 taxonomy."""
    if actor_kind == "admin":
        return HistoryRecordType.OBSERVATION_ADMIN
    return HistoryRecordType.OBSERVATION_CHILD
