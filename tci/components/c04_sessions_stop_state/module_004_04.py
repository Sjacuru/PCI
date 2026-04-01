"""
FILE: tci/components/c04_sessions_stop_state/module_004_04.py
MODULE: MODULE-004-04 — Action Risk Classification Surface (Session-Related)
EPIC: EPIC-004 — Session Governance
RESPONSIBILITY: Surface session-related actions as high-impact vs low-risk per PRD classification to support downstream approval gates.
EXPORTS: action_type
DEPENDS_ON: MODULE-004-01; MODULE-004-02; MODULE-004-03
ACCEPTANCE_CRITERIA:
  - [ ] The system classifies time adjustments and Judge-proposed actions as high-impact and requires mother approval before execution (FR-104).
  - [ ] The system classifies automatic session time consumption as low-risk and permits it to proceed without explicit mother approval step (FR-104).
HUMAN_REVIEW: No
"""

from __future__ import annotations

from enum import Enum

from tci.components.c07_governance_rules_authority.module_010_02 import ActionImpact

class SessionRelatedActionKind(str, Enum):
    """
    FR-104 session-facing slice: discretionary adjustments and Judge proposals vs automatic consumption.
    """

    AUTOMATIC_SESSION_TIME_CONSUMPTION = "automatic_session_time_consumption"
    DISCRETIONARY_TIME_ADJUSTMENT = "discretionary_time_adjustment"
    JUDGE_PROPOSED_SESSION_OR_TIME_ACTION = "judge_proposed_session_or_time_action"


# Export alias per module header (kind enum is the session action type surface).
action_type = SessionRelatedActionKind


def classify_session_related_impact(kind: SessionRelatedActionKind) -> ActionImpact:
    """FR-104: map session-related actions to approval-gate impact."""
    if kind == SessionRelatedActionKind.AUTOMATIC_SESSION_TIME_CONSUMPTION:
        return ActionImpact.LOW_RISK
    return ActionImpact.HIGH_IMPACT
