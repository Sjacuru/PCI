"""
FILE: tci/components/c05_requests_cases_decisions/module_005_03.py
MODULE: MODULE-005-03 — Case Construction + Submission Contract (Admin)
EPIC: EPIC-005 — Child Time Requests & Case Management
RESPONSIBILITY: Allow admins to create a case referencing relevant household information and submit it for Judge evaluation.
EXPORTS: CaseStatus; CaseReference; CaseRecord; create_case; submit_case; get_case; mark_case_decided; mark_case_submitted
DEPENDS_ON: MODULE-005-02; MODULE-008-01
ACCEPTANCE_CRITERIA:
  - [ ] An admin can create a case that references relevant household information and submit it for Judge evaluation (FR-023).
  - [ ] The case supports situations beyond time adjustments, such as rule interpretation or conflict resolution (FR-023).
  - [ ] A case evaluation can result in recommendations not limited to adding/removing time (FR-028).
  - [ ] The evaluation output is stored with timestamp and is reviewable by the mother (FR-028).
HUMAN_REVIEW: No
"""

from __future__ import annotations

from dataclasses import dataclass, replace
from datetime import datetime, timezone
from enum import Enum
from uuid import uuid4

from tci.components.c05_requests_cases_decisions.module_005_02 import (
    JudgeEvaluationLinkage,
    trigger_judge_for_case,
)
from tci.components.c09_history_audit.module_008_01 import HistoryRecordType


class CaseStatus(str, Enum):
    DRAFT = "draft"
    AWAITING_FINAL_DECISION = "awaiting_final_decision"
    DECIDED = "decided"


@dataclass(frozen=True)
class CaseReference:
    """Typed pointer into history / domain records (MODULE-008-01 taxonomy)."""

    record_type: HistoryRecordType
    record_ref: str


@dataclass(frozen=True)
class CaseRecord:
    case_id: str
    references: tuple[CaseReference, ...]
    summary_text: str
    created_by_actor_id: str
    primary_child_id: str
    created_at_utc: datetime
    status: CaseStatus


_cases: dict[str, CaseRecord] = {}


def create_case(
    *,
    references: tuple[CaseReference, ...],
    summary_text: str,
    created_by_actor_id: str,
    primary_child_id: str,
    created_at: datetime | None = None,
) -> CaseRecord:
    rec = CaseRecord(
        case_id=str(uuid4()),
        references=references,
        summary_text=summary_text,
        created_by_actor_id=created_by_actor_id,
        primary_child_id=primary_child_id,
        created_at_utc=created_at or datetime.now(timezone.utc),
        status=CaseStatus.DRAFT,
    )
    _cases[rec.case_id] = rec
    return rec


def get_case(case_id: str) -> CaseRecord | None:
    return _cases.get(case_id)


def mark_case_status(case_id: str, status: CaseStatus) -> CaseRecord:
    cur = _cases.get(case_id)
    if cur is None:
        raise KeyError(f"unknown case {case_id!r}")
    updated = replace(cur, status=status)
    _cases[case_id] = updated
    return updated


def mark_case_submitted(case_id: str) -> CaseRecord:
    return mark_case_status(case_id, CaseStatus.AWAITING_FINAL_DECISION)


def mark_case_decided(case_id: str) -> CaseRecord:
    return mark_case_status(case_id, CaseStatus.DECIDED)


def submit_case(case_id: str) -> JudgeEvaluationLinkage:
    case = get_case(case_id)
    if case is None:
        raise KeyError(f"unknown case {case_id!r}")
    if case.status != CaseStatus.DRAFT:
        raise ValueError("case must be in draft state to submit for Judge evaluation")
    return trigger_judge_for_case(case_id)


def _reset_cases_for_testing() -> None:
    _cases.clear()
