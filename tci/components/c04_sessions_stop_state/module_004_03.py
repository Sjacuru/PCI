"""
FILE: tci/components/c04_sessions_stop_state/module_004_03.py
MODULE: MODULE-004-03 — Administrative Stop-State Enforcement
EPIC: EPIC-004 — Session Governance
RESPONSIBILITY: Apply/clear administrative stop state; stop active sessions; block new starts until cleared (FR-045).
EXPORTS: apply_administrative_stop; clear_administrative_stop; is_stop_active_for_child; apply_stop; clear_stop
DEPENDS_ON: MODULE-004-02
ACCEPTANCE_CRITERIA:
  - [ ] When stop state is applied, the system marks any active session as stopped (FR-045).
  - [ ] While stop state is active, the system prevents starting a new session for that child until cleared by an administrator (FR-045).
HUMAN_REVIEW: No
"""

from __future__ import annotations

from datetime import datetime, timezone

from tci.components.c04_sessions_stop_state.module_004_02 import list_active_sessions_for_child, stop_session

_stopped_children: set[str] = set()


def apply_administrative_stop(child_id: str, at_utc: datetime | None = None) -> None:
    _stopped_children.add(child_id)
    now = at_utc or datetime.now(timezone.utc)
    for rec in list_active_sessions_for_child(child_id):
        stop_session(rec.session_id, now)


def clear_administrative_stop(child_id: str) -> None:
    _stopped_children.discard(child_id)


def is_stop_active_for_child(child_id: str) -> bool:
    return child_id in _stopped_children


def apply_stop(child_id: str, at_utc: datetime | None = None) -> None:
    """Alias aligned with historical stub naming."""
    apply_administrative_stop(child_id, at_utc)


def clear_stop(child_id: str) -> None:
    """Alias aligned with historical stub naming."""
    clear_administrative_stop(child_id)
