"""
FILE: tci/components/c01_identity_household/module_001_01.py
MODULE: MODULE-001-01 — Household Boundary & Record Association
EPIC: EPIC-001 — Household & User Management
RESPONSIBILITY: Enforce single-household scope and require every in-scope record to carry the canonical household identifier.
EXPORTS: CANONICAL_HOUSEHOLD_ID; HouseholdScopedRecord; assert_record_household; reject_second_household_creation
DEPENDS_ON: (none)
ACCEPTANCE_CRITERIA:
  - [ ] Creating a second household boundary is not supported; all created records belong to the one household (FR-001).
  - [ ] For any record type in scope (users, schedules, observations, requests, decisions), the system associates it with the household (FR-001).
HUMAN_REVIEW: No — FR-001 household boundary contract implemented; verified by
  `tests/tci/components/c01_identity_household/test_module_001_01.py`. Gate cleared 2026-04-01
  (see `Plan/PIPELINE.md` module review log).
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any


CANONICAL_HOUSEHOLD_ID = "household:primary"


@dataclass(frozen=True)
class HouseholdScopedRecord:
    record_id: str
    record_kind: str
    household_id: str
    payload: dict[str, Any]


def assert_record_household(record: HouseholdScopedRecord) -> None:
    if record.household_id != CANONICAL_HOUSEHOLD_ID:
        raise ValueError(
            f"FR-001: record {record.record_id} must belong to {CANONICAL_HOUSEHOLD_ID}"
        )


def reject_second_household_creation(attempted_household_id: str) -> None:
    if attempted_household_id != CANONICAL_HOUSEHOLD_ID:
        raise ValueError("FR-001: only one household boundary is supported")
