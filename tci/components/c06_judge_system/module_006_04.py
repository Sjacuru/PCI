"""
FILE: tci/components/c06_judge_system/module_006_04.py
MODULE: MODULE-006-04 — No-Autonomous-Execution Guard (Mother Approval Required)
EPIC: EPIC-006 — The Judge System
RESPONSIBILITY: Ensure Judge-proposed actions never execute without explicit mother approval, and that mother can reject/modify proposals before final decision.
EXPORTS: ExecutionDecision; judge_proposal_executable
DEPENDS_ON: MODULE-010-02; MODULE-006-02
ACCEPTANCE_CRITERIA:
  - [ ] A Judge-proposed action does not execute until an explicit mother approval event is recorded (FR-100).
  - [ ] The mother can reject or modify the Judge’s proposal before recording a final decision (FR-100).
HUMAN_REVIEW: No — FR-100 guard is implemented: `judge_proposal_executable` forces high-impact gating via
  MODULE-010-02, with explicit `ExecutionDecision` reasons; verified by
  `tests/tci/components/c06_judge_system/test_module_006_04.py`. Callers must still invoke this guard before
  any Judge-linked execution. Gate formally cleared 2026-04-01 (see `Plan/PIPELINE.md` module review log).
"""

from __future__ import annotations

from dataclasses import dataclass, replace

from tci.components.c06_judge_system.module_006_02 import EvaluationOutput
from tci.components.c07_governance_rules_authority.module_010_02 import (
    ActionImpact,
    ApprovalEvent,
    ProposedAction,
    Role,
    gate_high_impact_execution,
)


@dataclass(frozen=True)
class ExecutionDecision:
    executable: bool
    reason: str


def _mother_events_for_action(
    action_id: str, mother_events: list[ApprovalEvent]
) -> list[ApprovalEvent]:
    return [
        ev
        for ev in mother_events
        if ev.action_id == action_id and ev.actor_role == Role.MOTHER
    ]


def judge_proposal_executable(
    evaluation: EvaluationOutput,
    proposed: ProposedAction,
    mother_events: list[ApprovalEvent],
) -> ExecutionDecision:
    """
    FR-100: Judge outputs never drive autonomous execution. Every Judge-linked `ProposedAction` is
    treated as high-impact for this gate (even if `proposed.impact` were LOW_RISK) so mother approval
    cannot be bypassed.

    Rejection / “modify before final” (FR-100): a later mother event with ``approved=False`` blocks
    execution; a new proposal after modification should use a new ``action_id`` + fresh approval flow.
    """
    _ = evaluation  # Correlation for callers / persistence; gate is keyed by ``proposed.action_id``.
    proposed_for_gate = replace(proposed, impact=ActionImpact.HIGH_IMPACT)
    allowed = gate_high_impact_execution(proposed_for_gate, mother_events)
    if allowed:
        return ExecutionDecision(
            True,
            "FR-100: mother approval recorded for this Judge-proposed action (MODULE-010-02)",
        )

    mine = _mother_events_for_action(proposed.action_id, mother_events)
    if not mine:
        return ExecutionDecision(
            False,
            "FR-100: blocked — no mother approval event for this action_id",
        )
    latest = max(mine, key=lambda e: e.timestamp_utc)
    if latest.approved is False:
        return ExecutionDecision(
            False,
            "FR-100: mother rejected proposal; execution blocked (may submit revised proposal)",
        )
    return ExecutionDecision(
        False,
        "FR-100: blocked until explicit mother approval (MODULE-010-02)",
    )
