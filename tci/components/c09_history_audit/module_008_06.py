"""
FILE: tci/components/c09_history_audit/module_008_06.py
MODULE: MODULE-008-06 — Admin Child History View Contract (Across Record Types)
EPIC: EPIC-008 — Observations & History
RESPONSIBILITY: Provide an admin-visible child history view contract that returns time changes, observations, Judge summaries, and final decisions sorted by timestamp.
EXPORTS: AdminChildHistoryRow; register_judge_summary_for_admin_history; ingest_observation_for_admin_history; build_admin_child_history
DEPENDS_ON: MODULE-008-01; MODULE-008-02; MODULE-008-04; MODULE-008-05
ACCEPTANCE_CRITERIA:
  - [ ] An admin can view the four record types for a selected child in one history view (FR-044).
  - [ ] The history view is sorted by timestamp (FR-044).
HUMAN_REVIEW: No
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime

from tci.components.c09_history_audit.module_008_01 import HistoryRecordType
from tci.components.c09_history_audit.module_008_04 import list_time_changes_for_child
from tci.components.c09_history_audit.module_008_05 import list_final_decision_logs_for_child
from tci.components.c10_observations.module_008_02 import (
    ObservationRecord,
    observation_history_record_type,
)


@dataclass(frozen=True)
class AdminChildHistoryRow:
    """Single row in the merged admin-visible history (FR-044)."""

    sort_timestamp_utc: datetime
    record_type: HistoryRecordType
    reference_id: str
    summary_line: str
    child_id: str


_judge_rows_by_child: dict[str, list[AdminChildHistoryRow]] = {}
_observation_rows_by_child: dict[str, list[AdminChildHistoryRow]] = {}


def register_judge_summary_for_admin_history(
    *,
    child_id: str,
    sort_timestamp_utc: datetime,
    summary_id: str,
    headline: str,
) -> AdminChildHistoryRow:
    row = AdminChildHistoryRow(
        sort_timestamp_utc=sort_timestamp_utc,
        record_type=HistoryRecordType.JUDGE_SUMMARY,
        reference_id=summary_id,
        summary_line=headline,
        child_id=child_id,
    )
    _judge_rows_by_child.setdefault(child_id, []).append(row)
    return row


def ingest_observation_for_admin_history(record: ObservationRecord) -> AdminChildHistoryRow:
    """Project a MODULE-008-02 observation into the admin history stream (call after create_observation)."""
    kind = observation_history_record_type(record)
    row = AdminChildHistoryRow(
        sort_timestamp_utc=record.recorded_at_utc,
        record_type=kind,
        reference_id=record.observation_id,
        summary_line=(record.text[:120] + "…") if len(record.text) > 120 else record.text,
        child_id=record.subject_child_id,
    )
    _observation_rows_by_child.setdefault(record.subject_child_id, []).append(row)
    return row


def build_admin_child_history(*, child_id: str) -> list[AdminChildHistoryRow]:
    rows: list[AdminChildHistoryRow] = []

    for tc in list_time_changes_for_child(child_id):
        rows.append(
            AdminChildHistoryRow(
                sort_timestamp_utc=tc.recorded_at_utc,
                record_type=HistoryRecordType.TIME_CHANGE,
                reference_id=tc.log_id,
                summary_line=f"{tc.change_kind.value} {tc.amount_hhmm} — {tc.reason}",
                child_id=child_id,
            )
        )

    rows.extend(_observation_rows_by_child.get(child_id, []))

    for jr in _judge_rows_by_child.get(child_id, []):
        rows.append(jr)

    for fd in list_final_decision_logs_for_child(child_id):
        rows.append(
            AdminChildHistoryRow(
                sort_timestamp_utc=fd.decided_at_utc,
                record_type=HistoryRecordType.FINAL_DECISION_SUMMARY,
                reference_id=fd.decision_id,
                summary_line=fd.decision_summary,
                child_id=child_id,
            )
        )

    rows.sort(key=lambda r: r.sort_timestamp_utc)
    return rows


def _reset_admin_history_indexes_for_testing() -> None:
    _judge_rows_by_child.clear()
    _observation_rows_by_child.clear()
