"""
FILE: tci/components/c07_governance_rules_authority/module_010_01.py
MODULE: MODULE-010-01 — Household Rules Registry + Retrieval Contract
EPIC: EPIC-010 — Rules, Decisions & Parent Authority
RESPONSIBILITY: Store and retrieve household rules, including severity organization and reward/penalty rule types, as inputs to decision flows and Judge evaluations.
EXPORTS: rule, query_rules
DEPENDS_ON: (none — in-memory registry; consumed by MODULE-006-01, MODULE-010-03, and workflows)
ACCEPTANCE_CRITERIA:
  - [ ] The system supports household rules in the format described by the PRD (FR-031).
  - [ ] Rules are available for use by decision flows that depend on them (FR-031).
  - [ ] Rules can be organized by severity as described in the PRD (FR-032).
  - [ ] Severity organization is reflected when rules are reviewed and applied in decision context (FR-032).
  - [ ] The system supports reward and penalty rules as described in the PRD (FR-033).
  - [ ] Stored rule definitions are retrievable for review in household governance workflows (FR-033).
HUMAN_REVIEW: No
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from enum import Enum
from uuid import uuid4


class RuleSeverity(str, Enum):
    """FR-032: rules organized by severity for review/application ordering."""

    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


class RuleKind(str, Enum):
    """FR-033: reward vs penalty rule types."""

    REWARD = "reward"
    PENALTY = "penalty"


@dataclass(frozen=True)
class HouseholdRule:
    """FR-031: natural-language household rule with governance metadata."""

    rule_id: str
    household_id: str
    text: str
    severity: RuleSeverity
    kind: RuleKind
    created_at_utc: datetime


# Public alias per module exports list.
rule = HouseholdRule

_rules: dict[str, HouseholdRule] = {}


def register_household_rule(
    *,
    household_id: str,
    text: str,
    severity: RuleSeverity,
    kind: RuleKind,
    rule_id: str | None = None,
    created_at_utc: datetime | None = None,
) -> HouseholdRule:
    rid = rule_id or str(uuid4())
    rec = HouseholdRule(
        rule_id=rid,
        household_id=household_id,
        text=text,
        severity=severity,
        kind=kind,
        created_at_utc=created_at_utc or datetime.now(timezone.utc),
    )
    _rules[rid] = rec
    return rec


def query_rules(
    household_id: str,
    *,
    severity: RuleSeverity | None = None,
    kind: RuleKind | None = None,
) -> tuple[HouseholdRule, ...]:
    """
    FR-031/FR-032/FR-033: retrievable rules for decision flows and review.
    Results are ordered by severity (LOW→MEDIUM→HIGH) then creation time.
    """
    rows = [r for r in _rules.values() if r.household_id == household_id]
    if severity is not None:
        rows = [r for r in rows if r.severity == severity]
    if kind is not None:
        rows = [r for r in rows if r.kind == kind]
    order = {RuleSeverity.LOW: 0, RuleSeverity.MEDIUM: 1, RuleSeverity.HIGH: 2}
    rows.sort(key=lambda r: (order[r.severity], r.created_at_utc, r.rule_id))
    return tuple(rows)


def _reset_rules_registry_for_testing() -> None:
    _rules.clear()
