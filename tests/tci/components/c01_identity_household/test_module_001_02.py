"""Tests MODULE-001-02 — Role model + predicates (EPIC-001)."""

from __future__ import annotations

import unittest

from tci.components.c01_identity_household.module_001_01 import CANONICAL_HOUSEHOLD_ID
from tci.components.c01_identity_household.module_001_02 import (
    PrimaryRole,
    assert_roles_scoped_to_single_household,
    child_cannot_access_admin_surface,
    user_has_administrative_privilege,
)


class Test_MODULE_001_02(unittest.TestCase):
    def test_fr002_admin_roles(self) -> None:
        self.assertTrue(user_has_administrative_privilege(PrimaryRole.MOTHER))
        self.assertTrue(user_has_administrative_privilege(PrimaryRole.FATHER))
        self.assertFalse(user_has_administrative_privilege(PrimaryRole.CHILD))

    def test_fr002_child_blocked_from_admin_surface(self) -> None:
        self.assertTrue(child_cannot_access_admin_surface(PrimaryRole.CHILD))
        self.assertFalse(child_cannot_access_admin_surface(PrimaryRole.FATHER))

    def test_depends_on_001_boundary(self) -> None:
        assert_roles_scoped_to_single_household(CANONICAL_HOUSEHOLD_ID)
