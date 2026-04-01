"""
FILE: tci/components/c05_requests_cases_decisions/module_005_04.py
MODULE: MODULE-005-04 — Final Decision Recording + Manual Escalation Control
EPIC: EPIC-005 — Child Time Requests & Case Management
RESPONSIBILITY: Record final decisions for requests/cases with required fields/linkage, and enforce that denied requests do not auto-escalate unless explicitly escalated by an admin.
EXPORTS: FinalDecisionState; FinalDecisionRecord; record_decision; escalate_denied_request
DEPENDS_ON: MODULE-005-01; MODULE-005-02; MODULE-005-03; MODULE-008-05
ACCEPTANCE_CRITERIA:
  - [ ] Final decision records include state (approved/denied/modified), final actor identity, decision summary, and timestamp (FR-037).
  - [ ] The decision record is linked to the originating request or case (FR-037).
  - [ ] Denying a time request records a final denial without automatically creating a case (FR-118).
  - [ ] Escalation to a case occurs only when an admin initiates it, and the created case is linked to the original request (FR-118).
HUMAN_REVIEW: No
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from enum import Enum
from typing import Literal
from uuid import uuid4

from tci.components.c05_requests_cases_decisions import module_005_01, module_005_02, module_005_03
from tci.components.c05_requests_cases_decisions.module_005_03 import CaseRecord, CaseReference
from tci.components.c09_history_audit.module_008_01 import HistoryRecordType
from tci.components.c09_history_audit.module_008_05 import log_final_decision_audit, origin_link


class FinalDecisionState(str, Enum):
    APPROVED = "approved"
    DENIED = "denied"
    MODIFIED = "modified"


@dataclass(frozen=True)
class FinalDecisionRecord:
    decision_id: str
    target_kind: Literal["time_request", "case"]
    target_id: str
    state: FinalDecisionState
    actor_id: str
    summary: str
    decided_at_utc: datetime


def record_decision(
    *,
    target_kind: Literal["time_request", "case"],
    target_id: str,
    state: FinalDecisionState,
    actor_id: str,
    summary: str,
    decided_at: datetime | None = None,
) -> FinalDecisionRecord:
    if not module_005_02.judge_evaluation_recorded_for_origin(target_id):
        raise ValueError("Judge evaluation must exist before recording a final decision (FR-017).")

    ts = decided_at or datetime.now(timezone.utc)
    decision_id = str(uuid4())

    if target_kind == "time_request":
        req = module_005_01.get_time_request(target_id)
        if req is None:
            raise KeyError(f"unknown time request {target_id!r}")
        child_id = req.child_id
        olink = origin_link(request_id=target_id)
        module_005_01.mark_request_status(target_id, module_005_01.TimeRequestStatus.DECIDED)
    else:
        case = module_005_03.get_case(target_id)
        if case is None:
            raise KeyError(f"unknown case {target_id!r}")
        child_id = case.primary_child_id
        olink = origin_link(case_id=target_id)
        module_005_03.mark_case_decided(target_id)

    log_final_decision_audit(
        decision_id=decision_id,
        decision_summary=summary,
        actor_id=actor_id,
        origin=olink,
        child_id=child_id,
        at=ts,
    )

    return FinalDecisionRecord(
        decision_id=decision_id,
        target_kind=target_kind,
        target_id=target_id,
        state=state,
        actor_id=actor_id,
        summary=summary,
        decided_at_utc=ts,
    )


def escalate_denied_request(
    *,
    request_id: str,
    admin_actor_id: str,
    case_summary: str,
    primary_child_id: str | None = None,
) -> CaseRecord:
    """
    FR-118: explicit admin escalation only — does not run automatically on denial.
    """
    req = module_005_01.get_time_request(request_id)
    if req is None:
        raise KeyError(f"unknown time request {request_id!r}")
    child = primary_child_id or req.child_id
    refs = (CaseReference(record_type=HistoryRecordType.TIME_REQUEST, record_ref=request_id),)
    return module_005_03.create_case(
        references=refs,
        summary_text=case_summary,
        created_by_actor_id=admin_actor_id,
        primary_child_id=child,
    )
