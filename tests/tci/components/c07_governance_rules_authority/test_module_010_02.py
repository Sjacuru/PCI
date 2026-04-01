"""
FILE: tests/tci/components/c07_governance_rules_authority/test_module_010_02.py
MODULE: MODULE-010-02 — Approval Gate + Authority Enforcement Contract (Mother Final, Father Proxy)
EPIC: EPIC-010 — Rules, Decisions & Parent Authority
RESPONSIBILITY: Unit tests for MODULE-010-02 acceptance criteria
EXPORTS: N/A
DEPENDS_ON: MODULE-010-02
ACCEPTANCE_CRITERIA:
  - [ ] Any high-impact action affecting time balance, session approval, or recorded consequence does not execute until a mother approval event is recorded (FR-035).
  - [ ] Mother approvals are recorded with timestamp and actor identity (FR-035).
  - [ ] Father decisions can be overridden by mother later, and both are recorded with actor and timestamp (FR-105).
  - [ ] There is no “unavailable” status requirement; mother retains final veto authority at all times (FR-105).
HUMAN_REVIEW: No
"""

from __future__ import annotations

import unittest
from datetime import datetime, timezone

from tci.components.c01_identity_household.module_001_02 import PrimaryRole
from tci.components.c07_governance_rules_authority.module_010_02 import (
    ActionImpact,
    ProposedAction,
    Role,
    gate_high_impact_execution,
    record_father_action,
    record_mother_approval,
    record_mother_override,
    requires_mother_approval,
)


class Test_MODULE_010_02(unittest.TestCase):
    def test_role_is_canonical_primary_role_type(self) -> None:
        self.assertIs(Role, PrimaryRole)

    def test_high_impact_requires_mother_approval(self) -> None:
        self.assertTrue(requires_mother_approval(ActionImpact.HIGH_IMPACT))
        self.assertFalse(requires_mother_approval(ActionImpact.LOW_RISK))

    def test_fr035_blocks_until_mother_approval(self) -> None:
        p = ProposedAction(
            action_id="a1",
            impact=ActionImpact.HIGH_IMPACT,
            summary="x",
            proposed_by_role=Role.FATHER,
        )
        self.assertFalse(gate_high_impact_execution(p, []))
        ev = record_mother_approval("a1", "m1", True)
        self.assertTrue(gate_high_impact_execution(p, [ev]))
        self.assertEqual(ev.actor_role, Role.MOTHER)
        self.assertIsNotNone(ev.timestamp_utc)

    def test_fr105_father_then_mother_override(self) -> None:
        f = record_father_action("a2", "f1", True)
        o = record_mother_override(f.event_id, "a2", "m1", False)
        self.assertEqual(f.actor_role, Role.FATHER)
        self.assertEqual(o.actor_role, Role.MOTHER)
        self.assertIsInstance(o.timestamp_utc, datetime)
        self.assertIsInstance(f.timestamp_utc, datetime)
        self.assertEqual(o.linked_prior_event_id, f.event_id)

    def test_fr105_latest_mother_event_wins_veto(self) -> None:
        p = ProposedAction(
            action_id="a3",
            impact=ActionImpact.HIGH_IMPACT,
            summary="y",
            proposed_by_role=Role.FATHER,
        )
        t0 = datetime(2026, 1, 1, 12, 0, 0, tzinfo=timezone.utc)
        t1 = datetime(2026, 1, 1, 13, 0, 0, tzinfo=timezone.utc)
        approve = record_mother_approval("a3", "m1", True, at=t0)
        veto = record_mother_approval("a3", "m1", False, at=t1)
        self.assertTrue(gate_high_impact_execution(p, [approve]))
        self.assertFalse(gate_high_impact_execution(p, [approve, veto]))

    def test_fr035_no_unavailable_state_father_alone_insufficient(self) -> None:
        p = ProposedAction(
            action_id="a4",
            impact=ActionImpact.HIGH_IMPACT,
            summary="z",
            proposed_by_role=Role.FATHER,
        )
        f = record_father_action("a4", "f1", True)
        self.assertFalse(gate_high_impact_execution(p, [f]))
