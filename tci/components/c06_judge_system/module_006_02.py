"""
FILE: tci/components/c06_judge_system/module_006_02.py
MODULE: MODULE-006-02 — Judge Evaluation Envelope (Recommendation + Optional Proposed Action)
EPIC: EPIC-006 — The Judge System
RESPONSIBILITY: Define the evaluation request/response contract for Judge outputs:
recommendation and optional proposed exact action (with parameters).
EXPORTS: EvaluationType; EvaluationRequest; EvaluationOutput;
build_evaluation_output_contract; FR101ReasoningTrailPolicyStatus; FR101_EFFECTIVE_POLICY_STATUS;
fr101_extended_reasoning_trail_persisted; fr101_mother_only_extended_judge_detail_enabled;
fr101_may_see_mother_only_judge_detail
DEPENDS_ON: MODULE-001-02; MODULE-006-01; MODULE-010-01
ACCEPTANCE_CRITERIA:
  - [ ] Judge evaluation output includes a recommendation and may include a proposed exact action (FR-099).
  - [ ] Each Judge evaluation is stored with timestamp and a reasoning summary (FR-099).
  - [ ] The system supports invoking the Judge for child time requests, exceptional sessions, and admin-submitted cases as described in the PRD (FR-101).
  - [ ] Judge evaluations may include recommendations beyond time adjustments, consistent with PRD scope (FR-101).
HUMAN_REVIEW: No — FR-099 envelope and FR-101 policy (summary + optional `mother_only_reasoning_detail`,
  mother-only visibility via `fr101_may_see_mother_only_judge_detail`) are fixed in this module; verified by
  `tests/tci/components/c06_judge_system/test_module_006_02.py`. Judge model wiring and persistence remain
  separate integration work. Gate formally cleared 2026-04-01 (see `Plan/PIPELINE.md` module review log).
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from enum import Enum
from typing import Any
from uuid import uuid4

from tci.components.c01_identity_household.module_001_02 import PrimaryRole


class EvaluationType(str, Enum):
    """FR-101: invocation scopes (labels only; no runtime dispatch in this module)."""

    CHILD_TIME_REQUEST = "child_time_request"
    EXCEPTIONAL_SESSION = "exceptional_session"
    ADMIN_CASE = "admin_case"
    BROADER_GOVERNANCE = "broader_governance"


class FR101ReasoningTrailPolicyStatus(str, Enum):
    """
    FR-101: Judge reasoning beyond FR-034 summary fields.
    MOTHER_ONLY_EXTENDED_DETAIL = extended detail may be stored and shown to the mother only
    (not father/child/admin in this policy encoding).
    Stakeholder-resolved for this codebase; do not treat as a pending open item.
    """

    PENDING_STAKEHOLDER_DECISION = "pending_stakeholder_decision"
    MOTHER_ONLY_EXTENDED_DETAIL = "mother_only_extended_detail"


FR101_EFFECTIVE_POLICY_STATUS = FR101ReasoningTrailPolicyStatus.MOTHER_ONLY_EXTENDED_DETAIL


def fr101_mother_only_extended_judge_detail_enabled() -> bool:
    return (
        FR101_EFFECTIVE_POLICY_STATUS
        == FR101ReasoningTrailPolicyStatus.MOTHER_ONLY_EXTENDED_DETAIL
    )


def fr101_extended_reasoning_trail_persisted() -> bool:
    """True when the contract may persist mother-only extended Judge detail (optional field on output/summary)."""
    return fr101_mother_only_extended_judge_detail_enabled()


def fr101_may_see_mother_only_judge_detail(role: PrimaryRole) -> bool:
    """FR-101 (stakeholder): extended Judge detail is visible only to the mother role."""
    return role == PrimaryRole.MOTHER


@dataclass(frozen=True)
class EvaluationRequest:
    """Inputs to an evaluation (no AI execution here)."""

    request_id: str
    evaluation_type: EvaluationType
    context_ref: str


@dataclass(frozen=True)
class EvaluationOutput:
    """
    Judge evaluation envelope (FR-099).
    FR-101: reasoning_summary remains the FR-034-style outline for broad consumers;
    mother_only_reasoning_detail holds extended narrative for the mother only when provided.
    """

    evaluation_id: str
    request_id: str
    recommendation: str
    proposed_action: dict[str, Any] | None
    reasoning_summary: str
    evaluated_at_utc: datetime
    mother_only_reasoning_detail: str | None = None


def build_evaluation_output_contract(
    request: EvaluationRequest,
    *,
    recommendation: str,
    proposed_action: dict[str, Any] | None = None,
    reasoning_summary: str = "",
    mother_only_reasoning_detail: str | None = None,
    evaluated_at_utc: datetime | None = None,
) -> EvaluationOutput:
    """
    Construct a conforming evaluation output record (no model inference).

    FR-099: callers must supply a non-empty ``reasoning_summary`` when persisting for audit;
    ``evaluated_at_utc`` defaults to UTC now.
    """
    return EvaluationOutput(
        evaluation_id=str(uuid4()),
        request_id=request.request_id,
        recommendation=recommendation,
        proposed_action=proposed_action,
        reasoning_summary=reasoning_summary,
        evaluated_at_utc=evaluated_at_utc or datetime.now(timezone.utc),
        mother_only_reasoning_detail=mother_only_reasoning_detail,
    )


evaluation_request = EvaluationRequest
evaluation_output = EvaluationOutput
