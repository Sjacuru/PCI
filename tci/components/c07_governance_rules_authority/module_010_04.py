"""
FILE: tci/components/c07_governance_rules_authority/module_010_04.py
MODULE: MODULE-010-04 — Decision Reversal Contract (Immutable History Preserved)
EPIC: EPIC-010 — Rules, Decisions & Parent Authority
RESPONSIBILITY: Create reversal records linked to original decisions while preserving immutability (original remains; reversal is additive).
EXPORTS: reverse_decision
DEPENDS_ON: MODULE-010-01; MODULE-010-02; MODULE-010-03
ACCEPTANCE_CRITERIA:
  - [ ] Mother can select a prior decision and create a reversal action linked to the original with a reason (FR-046).
  - [ ] Both original and reversal remain visible in history (FR-046).
  - [ ] State-changing actions result in stored records with timestamp and actor (NFR-005).
  - [ ] Records are immutable; reversals create new records rather than deleting originals (NFR-005).
  - [ ] Rules can be updated while prior decision records remain accessible and unchanged (NFR-006).
  - [ ] Decisions retain sufficient context to understand what rule basis applied at decision time (NFR-006).
HUMAN_REVIEW: No
"""

from __future__ import annotations

from typing import Any


# Stub-only module. No business logic in this phase.

def not_implemented(*args: Any, **kwargs: Any) -> None:
    raise NotImplementedError("Stub only")
