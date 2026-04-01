"""
FILE: tci/components/c03_time_balance_consumption/module_003_02.py
MODULE: MODULE-003-02 — Session Consumption Ledger Semantics (1:1, 10-minute updates, retroactive start)
EPIC: EPIC-003 — Time Balance & Debt Management
RESPONSIBILITY: One ledger per session; 1:1 elapsed minutes; 10-minute tick logging; retroactive start (FR-009).
EXPORTS: ConsumptionTick; SessionConsumptionLedger; register_session_ledger; append_ten_minute_tick; elapsed_consumed_minutes; total_logged_minutes; assert_one_ledger_per_session; unregister_session_ledger
DEPENDS_ON: MODULE-003-01
ACCEPTANCE_CRITERIA:
  - [ ] During an active session, 1 minute elapsed consumes 1 minute of time (FR-009).
  - [ ] During an active session, remaining balance updates at 10-minute intervals and a consumption event is logged (FR-009).
  - [ ] An admin can record a session start time in the past and the system deducts elapsed time from that timestamp (FR-009).
HUMAN_REVIEW: No
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Dict, List


@dataclass(frozen=True)
class ConsumptionTick:
    tick_index: int
    at_utc: datetime
    minutes: int


@dataclass
class SessionConsumptionLedger:
    session_id: str
    start_utc: datetime
    ticks: List[ConsumptionTick] = field(default_factory=list)


_ledgers: Dict[str, SessionConsumptionLedger] = {}


def assert_one_ledger_per_session(session_id: str) -> None:
    if session_id in _ledgers:
        raise ValueError("FR-009: at most one consumption ledger per session_id")


def register_session_ledger(session_id: str, start_utc: datetime) -> SessionConsumptionLedger:
    assert_one_ledger_per_session(session_id)
    lg = SessionConsumptionLedger(session_id=session_id, start_utc=start_utc)
    _ledgers[session_id] = lg
    return lg


def append_ten_minute_tick(session_id: str, at_utc: datetime, minutes: int = 10) -> ConsumptionTick:
    lg = _ledgers.get(session_id)
    if lg is None:
        raise KeyError(session_id)
    tick = ConsumptionTick(tick_index=len(lg.ticks), at_utc=at_utc, minutes=minutes)
    lg.ticks.append(tick)
    return tick


def elapsed_consumed_minutes(session_id: str, now_utc: datetime) -> int:
    lg = _ledgers.get(session_id)
    if lg is None:
        raise KeyError(session_id)
    delta = now_utc - lg.start_utc
    return max(0, int(delta.total_seconds() // 60))


def total_logged_minutes(session_id: str) -> int:
    lg = _ledgers.get(session_id)
    if lg is None:
        return 0
    return sum(t.minutes for t in lg.ticks)


def unregister_session_ledger(session_id: str) -> None:
    _ledgers.pop(session_id, None)
