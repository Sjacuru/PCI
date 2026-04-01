"""
FILE: tci/components/c05_requests_cases_decisions/module_005_02.py
MODULE: MODULE-005-02 — Judge Evaluation Trigger + Linkage (Requests/Cases)
EPIC: EPIC-005 — Child Time Requests & Case Management
RESPONSIBILITY: Ensure each request/case generates a Judge evaluation entry before a final decision is recorded, and maintain linkage between request/case ↔ Judge evaluation summary.
EXPORTS: JudgeEvaluationLinkage; trigger_judge_for_time_request; trigger_judge_for_case; judge_evaluation_recorded_for_origin; get_linkage_for_origin
DEPENDS_ON: MODULE-005-01; MODULE-005-03; MODULE-006-02; MODULE-006-03; MODULE-008-06
ACCEPTANCE_CRITERIA:
  - [ ] A submitted time request generates a Judge evaluation entry with timestamp and reasoning (FR-017).
  - [ ] A final approve/reject/modify decision is recorded after the Judge evaluation exists (FR-017).
  - [ ] A Judge evaluation may contain a recommendation only or a recommendation plus a proposed exact action with parameters (FR-030).
  - [ ] Proposed exact actions do not execute until mother approval is recorded (execution gating is defined by FR-100) (FR-030).
HUMAN_REVIEW: No
"""

from __future__ import annotations

from dataclasses import dataclass, replace
from datetime import datetime
from typing import Any, Literal

from tci.components.c05_requests_cases_decisions import module_005_01
from tci.components.c06_judge_system.module_006_02 import (
    EvaluationRequest,
    EvaluationType,
    build_evaluation_output_contract,
)
from tci.components.c06_judge_system.module_006_03 import get_summary, persist_summary
from tci.components.c09_history_audit.module_008_06 import register_judge_summary_for_admin_history


@dataclass(frozen=True)
class JudgeEvaluationLinkage:
    origin_kind: Literal["time_request", "case"]
    origin_id: str
    evaluation_id: str
    summary_id: str


_linkages: dict[str, JudgeEvaluationLinkage] = {}


def _register_linkage(link: JudgeEvaluationLinkage) -> None:
    _linkages[link.origin_id] = link


def get_linkage_for_origin(origin_id: str) -> JudgeEvaluationLinkage | None:
    return _linkages.get(origin_id)


def judge_evaluation_recorded_for_origin(origin_id: str) -> bool:
    link = _linkages.get(origin_id)
    if link is None:
        return False
    return get_summary(link.summary_id) is not None


def trigger_judge_for_time_request(
    request_id: str,
    *,
    recommendation: str = "",
    proposed_action: dict[str, Any] | None = None,
    reasoning_summary: str = "",
    evaluated_at: datetime | None = None,
) -> JudgeEvaluationLinkage:
    req = module_005_01.get_time_request(request_id)
    if req is None:
        raise KeyError(f"unknown time request {request_id!r}")

    eval_req = EvaluationRequest(
        request_id=f"judge_eval:{request_id}",
        evaluation_type=EvaluationType.CHILD_TIME_REQUEST,
        context_ref=request_id,
    )
    out = build_evaluation_output_contract(
        eval_req,
        recommendation=recommendation or "Judge recommendation pending detailed model.",
        proposed_action=proposed_action,
        reasoning_summary=reasoning_summary or "Reasoning outline (FR-034 / FR-101 scope).",
    )
    if evaluated_at is not None:
        out = replace(out, evaluated_at_utc=evaluated_at)

    summary = persist_summary(out, link_to_request_or_case=request_id)
    link = JudgeEvaluationLinkage(
        origin_kind="time_request",
        origin_id=request_id,
        evaluation_id=out.evaluation_id,
        summary_id=summary.summary_id,
    )
    _register_linkage(link)

    module_005_01.mark_request_status(request_id, module_005_01.TimeRequestStatus.AWAITING_FINAL_DECISION)

    register_judge_summary_for_admin_history(
        child_id=req.child_id,
        sort_timestamp_utc=summary.timestamp_utc,
        summary_id=summary.summary_id,
        headline=summary.recommendation[:200],
    )
    return link


def trigger_judge_for_case(
    case_id: str,
    *,
    recommendation: str = "",
    proposed_action: dict[str, Any] | None = None,
    reasoning_summary: str = "",
    evaluated_at: datetime | None = None,
) -> JudgeEvaluationLinkage:
    from tci.components.c05_requests_cases_decisions import module_005_03

    case = module_005_03.get_case(case_id)
    if case is None:
        raise KeyError(f"unknown case {case_id!r}")

    eval_req = EvaluationRequest(
        request_id=f"judge_eval:{case_id}",
        evaluation_type=EvaluationType.ADMIN_CASE,
        context_ref=case_id,
    )
    out = build_evaluation_output_contract(
        eval_req,
        recommendation=recommendation or "Judge recommendation for admin case.",
        proposed_action=proposed_action,
        reasoning_summary=reasoning_summary or "Reasoning outline (FR-034 / FR-101 scope).",
    )
    if evaluated_at is not None:
        out = replace(out, evaluated_at_utc=evaluated_at)

    summary = persist_summary(out, link_to_request_or_case=case_id)
    link = JudgeEvaluationLinkage(
        origin_kind="case",
        origin_id=case_id,
        evaluation_id=out.evaluation_id,
        summary_id=summary.summary_id,
    )
    _register_linkage(link)

    module_005_03.mark_case_submitted(case_id)

    register_judge_summary_for_admin_history(
        child_id=case.primary_child_id,
        sort_timestamp_utc=summary.timestamp_utc,
        summary_id=summary.summary_id,
        headline=summary.recommendation[:200],
    )
    return link


def _reset_judge_linkages_for_testing() -> None:
    _linkages.clear()


# FR-030 / FR-100: proposed_action on Judge output is not executed in this module; execution
# gating belongs to MODULE-010-02 and MODULE-006-04.
