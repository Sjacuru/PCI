"""
FILE: tci/components/c01_identity_household/module_001_03.py
MODULE: MODULE-001-03 — Child Profile Management
EPIC: EPIC-001 — Household & User Management
RESPONSIBILITY: Create/update child profile records (display fields + optional picture reference) scoped to the household (FR-003, FR-004).
EXPORTS: ChildProfile; upsert_child_profile; get_child_profile; list_child_profiles
DEPENDS_ON: MODULE-001-01; MODULE-001-02
ACCEPTANCE_CRITERIA:
  - [ ] An admin can create a child profile and later edit its display fields and save changes (FR-003).
  - [ ] The updated child profile information is visible in the child list after save (FR-003).
  - [ ] A profile can store one picture reference (FR-004).
  - [ ] The picture is displayed in the profile view and child listing when present (FR-004).
HUMAN_REVIEW: No — FR-003/FR-004 child profile contract implemented; verified by
  `tests/tci/components/c01_identity_household/test_module_001_03.py`. Gate cleared 2026-04-01
  (see `Plan/PIPELINE.md` module review log).
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any
from uuid import uuid4

from tci.components.c01_identity_household.module_001_01 import (
    CANONICAL_HOUSEHOLD_ID,
    HouseholdScopedRecord,
    assert_record_household,
)
from tci.components.c01_identity_household.module_001_02 import (
    PrimaryRole,
    user_has_administrative_privilege,
)


@dataclass
class ChildProfile:
    child_id: str
    household_id: str
    display_name: str
    picture_ref: str | None
    updated_at_utc: datetime
    extra: dict[str, Any] = field(default_factory=dict)


_profiles: dict[str, ChildProfile] = {}


def upsert_child_profile(
    *,
    child_id: str | None,
    display_name: str,
    picture_ref: str | None,
    actor_role: PrimaryRole,
    extra: dict[str, Any] | None = None,
) -> ChildProfile:
    if not user_has_administrative_privilege(actor_role):
        raise PermissionError("FR-003: only mother/father may manage child profiles")

    hid = CANONICAL_HOUSEHOLD_ID
    envelope = HouseholdScopedRecord(
        record_id=child_id or str(uuid4()),
        record_kind="child_profile",
        household_id=hid,
        payload={},
    )
    assert_record_household(envelope)

    cid = envelope.record_id
    now = datetime.now(timezone.utc)
    prof = _profiles.get(cid)
    if prof is None:
        prof = ChildProfile(
            child_id=cid,
            household_id=hid,
            display_name=display_name,
            picture_ref=picture_ref,
            updated_at_utc=now,
            extra=dict(extra or {}),
        )
        _profiles[cid] = prof
        return prof
    prof.display_name = display_name
    prof.picture_ref = picture_ref
    prof.updated_at_utc = now
    if extra is not None:
        prof.extra.update(extra)
    return prof


def get_child_profile(child_id: str) -> ChildProfile | None:
    return _profiles.get(child_id)


def list_child_profiles() -> tuple[ChildProfile, ...]:
    return tuple(_profiles.values())
