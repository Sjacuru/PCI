"""
FILE: tci/components/c05_requests_cases_decisions/module_005_01.py
MODULE: MODULE-005-01 — Child Time Request Intake + Admin Review Queue Contract
EPIC: EPIC-005 — Child Time Requests & Case Management
RESPONSIBILITY: Accept child time requests and represent an admin-review queue entry with required fields and status lifecycle.
EXPORTS: TimeRequestStatus; TimeRequestRecord; submit_request; get_time_request; list_admin_review_queue; mark_request_status
DEPENDS_ON: Cross-Epic: MODULE-001-02 / MODULE-001-03 (child identity exists; not imported — caller supplies child_id)
ACCEPTANCE_CRITERIA:
  - [ ] A child can submit a request associated with their own profile (FR-016).
  - [ ] The request appears in an admin review queue with timestamp, child identity, and requested time amount in HH:MM (FR-016).
HUMAN_REVIEW: No
"""

from __future__ import annotations

from dataclasses import dataclass, replace
from datetime import datetime, timezone
from enum import Enum
from uuid import uuid4


class TimeRequestStatus(str, Enum):
    """Lifecycle hooks for MODULE-005-02 / MODULE-005-04 (Judge linkage + final decision)."""

    SUBMITTED = "submitted"
    AWAITING_FINAL_DECISION = "awaiting_final_decision"
    DECIDED = "decided"


@dataclass(frozen=True)
class TimeRequestRecord:
    request_id: str
    child_id: str
    requested_hhmm: str
    submitted_at_utc: datetime
    status: TimeRequestStatus


_requests: dict[str, TimeRequestRecord] = {}


def submit_request(
    *,
    child_id: str,
    requested_time_hhmm: str,
    submitted_at: datetime | None = None,
) -> TimeRequestRecord:
    ts = submitted_at or datetime.now(timezone.utc)
    rec = TimeRequestRecord(
        request_id=str(uuid4()),
        child_id=child_id,
        requested_hhmm=requested_time_hhmm,
        submitted_at_utc=ts,
        status=TimeRequestStatus.SUBMITTED,
    )
    _requests[rec.request_id] = rec
    return rec


def get_time_request(request_id: str) -> TimeRequestRecord | None:
    return _requests.get(request_id)


def list_admin_review_queue() -> tuple[TimeRequestRecord, ...]:
    """Open items for admin review (not yet finally decided)."""
    return tuple(r for r in _requests.values() if r.status != TimeRequestStatus.DECIDED)


def mark_request_status(request_id: str, status: TimeRequestStatus) -> TimeRequestRecord:
    cur = _requests.get(request_id)
    if cur is None:
        raise KeyError(f"unknown time request {request_id!r}")
    updated = replace(cur, status=status)
    _requests[request_id] = updated
    return updated


def _reset_time_requests_for_testing() -> None:
    _requests.clear()
