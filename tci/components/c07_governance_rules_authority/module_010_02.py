"""
FILE: tci/components/c07_governance_rules_authority/module_010_02.py
MODULE: MODULE-010-02 — Approval Gate + Authority Enforcement Contract (Mother Final, Father Proxy)
EPIC: EPIC-010 — Rules, Decisions & Parent Authority
RESPONSIBILITY: Enforce that high-impact actions require explicit mother approval and that father actions are overrideable by mother with both decisions recorded.
EXPORTS: proposed_action; approval_event; ActionImpact; PrimaryRole; Role; ProposedAction; ApprovalEvent; requires_mother_approval; gate_high_impact_execution; record_mother_approval; record_father_action; record_mother_override
DEPENDS_ON: MODULE-001-02; MODULE-010-01; MODULE-004-04 (risk classification surface; optional)
ACCEPTANCE_CRITERIA:
  - [ ] Any high-impact action affecting time balance, session approval, or recorded consequence does not execute until a mother approval event is recorded (FR-035).
  - [ ] Mother approvals are recorded with timestamp and actor identity (FR-035).
  - [ ] Father decisions can be overridden by mother later, and both are recorded with actor and timestamp (FR-105).
  - [ ] There is no “unavailable” status requirement; mother retains final veto authority at all times (FR-105).
HUMAN_REVIEW: No — FR-035/FR-105 approval gate + latest-mother semantics; verified by
  `tests/tci/components/c07_governance_rules_authority/test_module_010_02.py`.
  Gate cleared 2026-04-01 (see `Plan/PIPELINE.md` module review log).
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from enum import Enum
from uuid import uuid4

from tci.components.c01_identity_household.module_001_02 import PrimaryRole

# Governance-facing alias; same type object as MODULE-001-02 PrimaryRole.
Role = PrimaryRole


class ActionImpact(str, Enum):
    """Per FR-035 / FR-104: high-impact requires mother approval before execution."""

    HIGH_IMPACT = "high_impact"
    LOW_RISK = "low_risk"


@dataclass(frozen=True)
class ProposedAction:
    """Domain-neutral proposal envelope (contract only; execution lives elsewhere)."""

    action_id: str
    impact: ActionImpact
    summary: str
    proposed_by_role: Role


@dataclass(frozen=True)
class ApprovalEvent:
    """Recorded approval / denial / override (audit-oriented fields only)."""

    event_id: str
    action_id: str
    actor_role: Role
    actor_id: str
    approved: bool | None  # None = modify/defer semantics not used in minimal contract
    timestamp_utc: datetime
    notes: str = ""
    linked_prior_event_id: str | None = None


def utcnow() -> datetime:
    return datetime.now(timezone.utc)


def requires_mother_approval(impact: ActionImpact) -> bool:
    return impact == ActionImpact.HIGH_IMPACT


def gate_high_impact_execution(
    proposed: ProposedAction,
    mother_approval_events: list[ApprovalEvent],
) -> bool:
    """
    FR-035 / FR-105: high-impact executes only when the **latest** mother event for this
    action approves. A later mother denial or override revokes earlier mother (or father-only)
    optimism — no separate “unavailable” state; mother veto remains effective until a new event.
    """
    if proposed.impact != ActionImpact.HIGH_IMPACT:
        return True
    mother_for_action = [
        ev
        for ev in mother_approval_events
        if ev.action_id == proposed.action_id and ev.actor_role == Role.MOTHER
    ]
    if not mother_for_action:
        return False
    latest = max(mother_for_action, key=lambda e: e.timestamp_utc)
    return latest.approved is True


def record_mother_approval(
    action_id: str,
    actor_id: str,
    approved: bool,
    *,
    notes: str = "",
    at: datetime | None = None,
) -> ApprovalEvent:
    return ApprovalEvent(
        event_id=str(uuid4()),
        action_id=action_id,
        actor_role=Role.MOTHER,
        actor_id=actor_id,
        approved=approved,
        timestamp_utc=at or utcnow(),
        notes=notes,
    )


def record_father_action(
    action_id: str,
    actor_id: str,
    approved: bool,
    *,
    notes: str = "",
    at: datetime | None = None,
) -> ApprovalEvent:
    """Father proxy decision; mother may override later (separate event)."""
    return ApprovalEvent(
        event_id=str(uuid4()),
        action_id=action_id,
        actor_role=Role.FATHER,
        actor_id=actor_id,
        approved=approved,
        timestamp_utc=at or utcnow(),
        notes=notes,
    )


def record_mother_override(
    prior_event_id: str,
    action_id: str,
    actor_id: str,
    new_approved: bool,
    *,
    notes: str = "",
    at: datetime | None = None,
) -> ApprovalEvent:
    """FR-105: additive override; prior events (e.g. father) remain; linkage kept for audit."""
    return ApprovalEvent(
        event_id=str(uuid4()),
        action_id=action_id,
        actor_role=Role.MOTHER,
        actor_id=actor_id,
        approved=new_approved,
        timestamp_utc=at or utcnow(),
        notes=notes,
        linked_prior_event_id=prior_event_id,
    )


# Public names for header EXPORTS line
proposed_action = ProposedAction
approval_event = ApprovalEvent
