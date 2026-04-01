"""
FILE: tci/components/c07_governance_rules_authority/module_010_03.py
MODULE: MODULE-010-03 — Low-Risk Auto-Execution Eligibility Contract
EPIC: EPIC-010 — Rules, Decisions & Parent Authority
RESPONSIBILITY: Allow low-risk actions to proceed without explicit mother approval when they match pre-approved rule criteria, while ensuring audit linkage requirements are met.
EXPORTS: candidate_action
DEPENDS_ON: MODULE-010-01
ACCEPTANCE_CRITERIA:
  - [ ] Low-risk actions that align with configured household rules execute without requiring a mother approval event (FR-036).
  - [ ] Executed low-risk actions are logged with timestamp and actor for audit (FR-036).
HUMAN_REVIEW: No
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from tci.components.c07_governance_rules_authority.module_010_01 import (
    HouseholdRule,
    RuleSeverity,
    query_rules,
)


@dataclass(frozen=True)
class CandidateAction:
    """Action under evaluation for FR-036 low-risk auto path."""

    action_id: str
    actor_id: str
    summary: str
    matched_rule_ids: tuple[str, ...]

# Export alias per module header.
candidate_action = CandidateAction

@dataclass(frozen=True)
class LowRiskAutoExecutionAuditRecord:
    """FR-036: timestamp + actor for executed low-risk auto actions."""

    audit_id: str
    action_id: str
    actor_id: str
    rule_ids: tuple[str, ...]
    executed_at_utc: datetime

_audit_log: list[LowRiskAutoExecutionAuditRecord] = []
_audit_seq = 0

def _next_audit_id() -> str:
    global _audit_seq
    _audit_seq += 1
    return f"lr-auto-{_audit_seq}"

def evaluate_low_risk_auto_execution(
    action: CandidateAction,
    *,
    household_id: str,
) -> tuple[bool, LowRiskAutoExecutionAuditRecord | None]:
    """
    FR-036: eligible when every matched rule exists, belongs to the household, and is LOW severity
    (pre-approved / low-risk band). Mother approval event is not required for this path.
    On success, append an audit record (timestamp + actor).
    """
    if not action.matched_rule_ids:
        return False, None
    applicable = {r.rule_id: r for r in query_rules(household_id)}
    rules: list[HouseholdRule] = []
    for rid in action.matched_rule_ids:
        hit = applicable.get(rid)
        if hit is None:
            return False, None
        rules.append(hit)
    if not all(r.severity == RuleSeverity.LOW for r in rules):
        return False, None

    rec = LowRiskAutoExecutionAuditRecord(
        audit_id=_next_audit_id(),
        action_id=action.action_id,
        actor_id=action.actor_id,
        rule_ids=action.matched_rule_ids,
        executed_at_utc=datetime.now(timezone.utc),
    )
    _audit_log.append(rec)
    return True, rec


def list_low_risk_auto_execution_audits() -> tuple[LowRiskAutoExecutionAuditRecord, ...]:
    return tuple(_audit_log)


def _reset_low_risk_auto_audit_for_testing() -> None:
    global _audit_seq
    _audit_log.clear()
    _audit_seq = 0
