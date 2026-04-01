"""
FILE: tci/components/c04_sessions_stop_state/module_004_02.py
MODULE: MODULE-004-02 — Session Lifecycle (Start/Stop) Contract
EPIC: EPIC-004 — Session Governance
RESPONSIBILITY: Start/stop session records; coordinate with consumption ledger; exceptional starts require MODULE-010-02 mother approval (FR-014, FR-015, FR-009 coupling).
EXPORTS: SessionRecord; start_session; stop_session; get_session; list_active_sessions_for_child
DEPENDS_ON: MODULE-004-01; MODULE-003-02; MODULE-010-02
ACCEPTANCE_CRITERIA:
  - [ ] Normal auto-approved requests can begin a session linked to consumption tracking (FR-014, FR-009).
  - [ ] Exceptional sessions do not start until mother approval is recorded (FR-015).
HUMAN_REVIEW: No
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Dict, List
from uuid import uuid4

from tci.components.c03_time_balance_consumption.module_003_02 import (
    register_session_ledger,
    unregister_session_ledger,
)
from tci.components.c04_sessions_stop_state.module_004_01 import ClassificationKind, ClassificationResult
from tci.components.c07_governance_rules_authority.module_010_02 import (
    ActionImpact,
    ApprovalEvent,
    ProposedAction,
    Role,
    gate_high_impact_execution,
)


@dataclass
class SessionRecord:
    session_id: str
    child_id: str
    classification: ClassificationResult
    start_utc: datetime
    stop_utc: datetime | None = None


_sessions: Dict[str, SessionRecord] = {}
_active_by_child: Dict[str, List[str]] = {}


def start_session(
    *,
    child_id: str,
    classification: ClassificationResult,
    start_utc: datetime,
    administrative_stop_active: bool,
    mother_events: list[ApprovalEvent],
    exceptional_action_id: str | None = None,
) -> SessionRecord:
    if administrative_stop_active:
        raise PermissionError("FR-045: cannot start session while administrative stop is active")

    if classification.kind == ClassificationKind.EXCEPTIONAL:
        eid = exceptional_action_id or str(uuid4())
        prop = ProposedAction(
            action_id=eid,
            impact=ActionImpact.HIGH_IMPACT,
            summary="exceptional session start",
            proposed_by_role=Role.MOTHER,
        )
        if not gate_high_impact_execution(prop, mother_events):
            raise PermissionError("FR-015: exceptional session blocked until mother approval")

    sid = str(uuid4())
    rec = SessionRecord(
        session_id=sid,
        child_id=child_id,
        classification=classification,
        start_utc=start_utc,
    )
    _sessions[sid] = rec
    _active_by_child.setdefault(child_id, []).append(sid)
    register_session_ledger(sid, start_utc)
    return rec


def stop_session(session_id: str, stop_utc: datetime | None = None) -> SessionRecord:
    rec = _sessions.get(session_id)
    if rec is None:
        raise KeyError(session_id)
    if rec.stop_utc is not None:
        return rec
    rec.stop_utc = stop_utc or datetime.now(timezone.utc)
    lst = _active_by_child.get(rec.child_id, [])
    if session_id in lst:
        lst.remove(session_id)
    unregister_session_ledger(session_id)
    return rec


def get_session(session_id: str) -> SessionRecord | None:
    return _sessions.get(session_id)


def list_active_sessions_for_child(child_id: str) -> tuple[SessionRecord, ...]:
    ids = _active_by_child.get(child_id, [])
    return tuple(_sessions[i] for i in ids if i in _sessions and _sessions[i].stop_utc is None)
