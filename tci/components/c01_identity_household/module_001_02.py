"""
FILE: tci/components/c01_identity_household/module_001_02.py
MODULE: MODULE-001-02 — Role Model (Mother/Father/Child) + Permission Predicates
EPIC: EPIC-001 — Household & User Management
RESPONSIBILITY: Represent the three primary roles and expose permission predicates for admin vs child surfaces (FR-002).
EXPORTS: PrimaryRole; user_has_administrative_privilege; child_cannot_access_admin_surface; assert_roles_scoped_to_single_household
DEPENDS_ON: MODULE-001-01
ACCEPTANCE_CRITERIA:
  - [ ] A user can be assigned exactly one role from {mother, father, child} (FR-002).
  - [ ] Child users cannot access administrative-only views/actions defined for mother/father (FR-002).
HUMAN_REVIEW: No — FR-002 role model + admin/child predicates implemented; verified by
  `tests/tci/components/c01_identity_household/test_module_001_02.py`. Gate cleared 2026-04-01
  (see `Plan/PIPELINE.md` module review log).
"""

from __future__ import annotations

from enum import Enum

from tci.components.c01_identity_household.module_001_01 import reject_second_household_creation


class PrimaryRole(str, Enum):
    """
    Canonical household actor role (FR-002). Same value set as governance `Role`
    in MODULE-010-02, which imports this type as `Role` for authority contracts.
    """

    MOTHER = "mother"
    FATHER = "father"
    CHILD = "child"


def user_has_administrative_privilege(role: PrimaryRole) -> bool:
    return role in (PrimaryRole.MOTHER, PrimaryRole.FATHER)


def child_cannot_access_admin_surface(role: PrimaryRole) -> bool:
    return role == PrimaryRole.CHILD


def assert_roles_scoped_to_single_household(household_id: str) -> None:
    reject_second_household_creation(household_id)
