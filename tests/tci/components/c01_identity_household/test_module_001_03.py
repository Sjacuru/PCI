"""Tests MODULE-001-03 — Child profiles (EPIC-001)."""

from __future__ import annotations

import unittest

from tci.components.c01_identity_household.module_001_02 import PrimaryRole
from tci.components.c01_identity_household.module_001_03 import (
    get_child_profile,
    list_child_profiles,
    upsert_child_profile,
)


class Test_MODULE_001_03(unittest.TestCase):
    def test_fr003_create_and_update(self) -> None:
        p = upsert_child_profile(
            child_id=None,
            display_name="Ada",
            picture_ref=None,
            actor_role=PrimaryRole.MOTHER,
        )
        self.assertTrue(p.child_id)
        p2 = upsert_child_profile(
            child_id=p.child_id,
            display_name="Ada L",
            picture_ref="pic://1",
            actor_role=PrimaryRole.FATHER,
        )
        self.assertEqual(p2.display_name, "Ada L")
        self.assertIn(p.child_id, [c.child_id for c in list_child_profiles()])

    def test_fr004_picture_ref(self) -> None:
        c = upsert_child_profile(
            child_id=None,
            display_name="B",
            picture_ref="ref",
            actor_role=PrimaryRole.MOTHER,
        )
        self.assertEqual(get_child_profile(c.child_id).picture_ref, "ref")

    def test_fr003_child_cannot_edit(self) -> None:
        with self.assertRaises(PermissionError):
            upsert_child_profile(
                child_id=None,
                display_name="X",
                picture_ref=None,
                actor_role=PrimaryRole.CHILD,
            )
