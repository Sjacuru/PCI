"""Tests MODULE-001-01 — Household Boundary & Record Association (EPIC-001)."""

from __future__ import annotations

import unittest

from tci.components.c01_identity_household.module_001_01 import (
    CANONICAL_HOUSEHOLD_ID,
    HouseholdScopedRecord,
    assert_record_household,
    reject_second_household_creation,
)


class Test_MODULE_001_01(unittest.TestCase):
    def test_fr001_canonical_record(self) -> None:
        r = HouseholdScopedRecord("r1", "schedule", CANONICAL_HOUSEHOLD_ID, {})
        assert_record_household(r)

    def test_fr001_rejects_foreign_household(self) -> None:
        r = HouseholdScopedRecord("r1", "x", "other", {})
        with self.assertRaises(ValueError):
            assert_record_household(r)

    def test_fr001_second_household_rejected(self) -> None:
        with self.assertRaises(ValueError):
            reject_second_household_creation("household:other")
