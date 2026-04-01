"""
FILE: tci/components/c08_commands/module_007_04.py
MODULE: MODULE-007-04 — Intent Confirmation Contract (High-Impact vs Low-Risk)
EPIC: EPIC-007 — Voice & Direct Command Interface
RESPONSIBILITY: Require intent confirmation before finalizing high-impact actions; allow low-risk commands to proceed while still logging interpretation.
EXPORTS: IntentConfirmationView; build_intent_confirmation; command_type_is_high_impact_for_confirmation
DEPENDS_ON: MODULE-007-01; MODULE-007-02; MODULE-007-03
ACCEPTANCE_CRITERIA:
  - [ ] The system returns an interpretation response describing what was understood prior to finalizing any high-impact action (FR-027).
  - [ ] For low-risk commands, the system may proceed but still logs the interpretation (FR-027).
HUMAN_REVIEW: No
"""

from __future__ import annotations

from dataclasses import dataclass

from tci.components.c08_commands.module_007_02 import CommandType, RouteResult
from tci.components.c08_commands.module_007_03 import resolve_clarification_need
from tci.components.c09_history_audit.module_008_03 import CommandInputMode, log_command_submission


@dataclass(frozen=True)
class IntentConfirmationView:
    interpretation_plain: str
    requires_explicit_confirmation_before_finalize: bool
    may_proceed_without_additional_confirmation: bool

_HIGH_IMPACT_COMMAND_TYPES = frozenset(
    {
        CommandType.TIME_ADJUSTMENT,
        CommandType.JUDGE_REQUEST,
        CommandType.REQUEST_DECISION,
        CommandType.SESSION_CONTROL,
    }
)

def command_type_is_high_impact_for_confirmation(command_type: CommandType | None) -> bool:
    """Aligns command intents with FR-104 high-impact band (time, judge, decisions, session control)."""
    if command_type is None:
        return True
    return command_type in _HIGH_IMPACT_COMMAND_TYPES

def build_intent_confirmation(
    *,
    route: RouteResult,
    interpretation_plain: str,
    actor_id: str,
    input_mode: CommandInputMode,
) -> IntentConfirmationView:
    """
    FR-027: always surface what was understood; gate high-impact until explicit confirmation elsewhere.
    Low-risk path may proceed; interpretation is logged here (MODULE-008-03) to satisfy FR-027 when used
    after routing without duplicating MODULE-007-01 intake logs — callers should choose one logging boundary.
    """
    inter, _clar = resolve_clarification_need(
        route, understood_summary=interpretation_plain
    )
    if not inter.allows_state_changing_execution:
        return IntentConfirmationView(
            interpretation_plain=interpretation_plain,
            requires_explicit_confirmation_before_finalize=True,
            may_proceed_without_additional_confirmation=False,
        )
    if command_type_is_high_impact_for_confirmation(route.command_type):
        return IntentConfirmationView(
            interpretation_plain=interpretation_plain,
            requires_explicit_confirmation_before_finalize=True,
            may_proceed_without_additional_confirmation=False,
        )
    log_command_submission(
        actor_id=actor_id,
        input_mode=input_mode,
        interpreted_intent=interpretation_plain[:500],
        outcome_state="low_risk_interpretation_acknowledged",
    )
    return IntentConfirmationView(
        interpretation_plain=interpretation_plain,
        requires_explicit_confirmation_before_finalize=False,
        may_proceed_without_additional_confirmation=True,
    )
