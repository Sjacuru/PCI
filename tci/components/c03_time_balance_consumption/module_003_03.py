"""
FILE: tci/components/c03_time_balance_consumption/module_003_03.py
MODULE: MODULE-003-03 — Manual Adjustments + Negative Balance + Weekly Debt Reset Semantics
EPIC: EPIC-003 — Time Balance & Debt Management
RESPONSIBILITY: Manual adjustments with audit fields; negative net; Monday debt reset helper (FR-011, FR-012, FR-013).
EXPORTS: ManualAdjustment; apply_manual_adjustment; net_after_adjustment; monday_debt_reset; adjustment_display_hhmm
DEPENDS_ON: MODULE-003-01
ACCEPTANCE_CRITERIA:
  - [ ] An admin can submit a positive or negative adjustment amount in HH:MM and the balance updates (FR-011).
  - [ ] The adjustment is recorded with timestamp, actor, and reason (FR-011).
  - [ ] If consumption or adjustment exceeds available balance, the stored balance becomes negative (FR-012).
  - [ ] Negative balances are displayed as a negative HH:MM value (FR-012).
  - [ ] A negative balance at end of Sunday is reset/erased on Monday such that the new week begins with the full scheduled balance (FR-013).
  - [ ] Within-week carryover rules do not apply across week boundary (FR-013).
HUMAN_REVIEW: No — FR-011..FR-013 manual adjustments + negative balance + Monday reset semantics
  implemented; verified by `tests/tci/components/c03_time_balance_consumption/test_module_003_03.py`.
  Gate cleared 2026-04-01 (see `Plan/PIPELINE.md` module review log).
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date, datetime, timezone
from uuid import uuid4

from tci.components.c03_time_balance_consumption.module_003_01 import format_signed_minutes_hhmm


@dataclass(frozen=True)
class ManualAdjustment:
    adjustment_id: str
    child_id: str
    actor_id: str
    delta_minutes: int
    reason: str
    recorded_at_utc: datetime


_adjustments: list[ManualAdjustment] = []


def apply_manual_adjustment(
    *,
    child_id: str,
    actor_id: str,
    delta_minutes: int,
    reason: str,
    at_utc: datetime | None = None,
) -> ManualAdjustment:
    adj = ManualAdjustment(
        adjustment_id=str(uuid4()),
        child_id=child_id,
        actor_id=actor_id,
        delta_minutes=delta_minutes,
        reason=reason,
        recorded_at_utc=at_utc or datetime.now(timezone.utc),
    )
    _adjustments.append(adj)
    return adj


def net_after_adjustment(current_net_minutes: int, delta_minutes: int) -> int:
    return current_net_minutes + delta_minutes


def monday_debt_reset(
    *,
    calendar_date: date,
    prior_net_minutes: int,
    scheduled_allowance_monday_minutes: int,
) -> tuple[int, str]:
    if calendar_date.weekday() != 0:
        return prior_net_minutes, "not Monday: no debt reset"
    if prior_net_minutes >= 0:
        return prior_net_minutes, "no negative debt to erase"
    new_remaining = scheduled_allowance_monday_minutes
    return new_remaining, "FR-013: negative debt cleared at Monday week boundary"


def adjustment_display_hhmm(adj: ManualAdjustment) -> str:
    return format_signed_minutes_hhmm(adj.delta_minutes)
