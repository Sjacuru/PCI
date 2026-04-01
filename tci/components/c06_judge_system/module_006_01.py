"""
FILE: tci/components/c06_judge_system/module_006_01.py
MODULE: MODULE-006-01 — Judge Input Assembly Contract (Seven Data Categories)
EPIC: EPIC-006 — The Judge System
RESPONSIBILITY: Assemble the Judge’s read-only inputs across the seven PRD-defined data categories for each evaluation request.
EXPORTS: evaluation_context
DEPENDS_ON: MODULE-006-02; MODULE-010-01
ACCEPTANCE_CRITERIA:
  - [ ] The Judge can access the data categories required for evaluation as defined in the PRD (FR-098).
  - [ ] The Judge can reference those categories when producing an evaluation summary for a request/case (FR-098).
  - [ ] Judge evaluation can reference each of the seven data categories listed in the PRD (FR-029).
  - [ ] Judge access to these categories is read-only for evaluation purposes (FR-029).
HUMAN_REVIEW: No
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from enum import Enum
from typing import Any

from tci.components.c06_judge_system.module_006_02 import EvaluationRequest
from tci.components.c07_governance_rules_authority.module_010_01 import query_rules


class JudgeDataCategory(str, Enum):
    """
    FR-029 seven information categories (read-only assembly for FR-098).
    Order matches PRD enumeration.
    """

    SCHEDULES = "schedules"
    TIME_BALANCES = "time_balances"
    OBSERVATIONS = "observations"
    PRIOR_DECISIONS = "prior_decisions"
    FAMILY_RULES = "family_rules"
    USER_IDENTITIES = "user_identities"
    COMMAND_HISTORY = "command_history"

@dataclass(frozen=True)
class ReadOnlyCategorySlice:
    """Immutable label + payload; callers must not mutate nested structures."""

    category: JudgeDataCategory
    payload: Mapping[str, Any]

@dataclass(frozen=True)
class JudgeEvaluationContext:
    """Assembled read-only inputs for one evaluation (FR-098 / FR-029)."""

    evaluation_request: EvaluationRequest
    household_id: str
    categories: tuple[ReadOnlyCategorySlice, ...]


# Export alias per module header.
evaluation_context = JudgeEvaluationContext


def assemble_judge_evaluation_context(
    request: EvaluationRequest,
    *,
    household_id: str,
    schedules: Mapping[str, Any],
    time_balances: Mapping[str, Any],
    observations: Mapping[str, Any],
    prior_decisions: Mapping[str, Any],
    user_identities: Mapping[str, Any],
    command_history: Mapping[str, Any],
) -> JudgeEvaluationContext:
    """
    Bundle the seven FR-029 categories. Family rules are populated from MODULE-010-01 for this household
    (rule text + metadata as a read-only mapping list).
    """
    rules = query_rules(household_id)
    family_rules_payload: dict[str, Any] = {
        "rules": tuple(
            {
                "rule_id": r.rule_id,
                "text": r.text,
                "severity": r.severity.value,
                "kind": r.kind.value,
                "created_at_utc": r.created_at_utc.isoformat(),
            }
            for r in rules
        )
    }
    cats: tuple[ReadOnlyCategorySlice, ...] = (
        ReadOnlyCategorySlice(JudgeDataCategory.SCHEDULES, schedules),
        ReadOnlyCategorySlice(JudgeDataCategory.TIME_BALANCES, time_balances),
        ReadOnlyCategorySlice(JudgeDataCategory.OBSERVATIONS, observations),
        ReadOnlyCategorySlice(JudgeDataCategory.PRIOR_DECISIONS, prior_decisions),
        ReadOnlyCategorySlice(JudgeDataCategory.FAMILY_RULES, family_rules_payload),
        ReadOnlyCategorySlice(JudgeDataCategory.USER_IDENTITIES, user_identities),
        ReadOnlyCategorySlice(JudgeDataCategory.COMMAND_HISTORY, command_history),
    )
    return JudgeEvaluationContext(
        evaluation_request=request,
        household_id=household_id,
        categories=cats,
    )


def category_by_key(
    ctx: JudgeEvaluationContext,
) -> dict[JudgeDataCategory, Mapping[str, Any]]:
    return {c.category: c.payload for c in ctx.categories}
