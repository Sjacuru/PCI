"""
FILE: tci/components/c06_judge_system/module_006_03.py
MODULE: MODULE-006-03 — Judge Summary Storage + Linkage Contract
EPIC: EPIC-006 — The Judge System
RESPONSIBILITY: Store a summary of each Judge evaluation and link it to the related request or case.
EXPORTS: JudgeSummary; persist_summary; get_summary; FR101_REASONING_TRAIL_NOTE; FR101_EFFECTIVE_POLICY_STATUS; fr101_extended_reasoning_trail_persisted; fr101_mother_only_extended_judge_detail_enabled
DEPENDS_ON: MODULE-006-02
ACCEPTANCE_CRITERIA:
  - [ ] Each Judge evaluation stores a summary with timestamp, recommendation, proposed action (if any), and reasoning outline (FR-034).
  - [ ] The stored summary is linked to the related request or case (FR-034).
HUMAN_REVIEW: No — FR-034 `JudgeSummary` + `persist_summary`/`get_summary`; FR-101 field pass-through from
  MODULE-006-02 only; verified by `tests/tci/components/c06_judge_system/test_module_006_03.py`.
  Gate cleared 2026-04-01 (see `Plan/PIPELINE.md` module review log).
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from typing import Any

from tci.components.c06_judge_system.module_006_02 import (
    EvaluationOutput,
    FR101_EFFECTIVE_POLICY_STATUS,
    fr101_extended_reasoning_trail_persisted,
    fr101_mother_only_extended_judge_detail_enabled,
)

# FR-101: optional mother-only field is stored as supplied by MODULE-006-02; FR-034 outline remains canonical for linkage.
FR101_REASONING_TRAIL_NOTE = (
    "FR-101: `mother_only_reasoning_detail` on `JudgeSummary` is optional storage only, sourced from "
    "`EvaluationOutput` (MODULE-006-02). This module does not produce extended reasoning text. "
    "FR-034 `reasoning_outline` maps to `EvaluationOutput.reasoning_summary`. "
    f"policy_status={FR101_EFFECTIVE_POLICY_STATUS.value}; "
    f"mother_only_extended_enabled={fr101_mother_only_extended_judge_detail_enabled()}; "
    f"extended_persist_slot_active={fr101_extended_reasoning_trail_persisted()}."
)


@dataclass(frozen=True)
class JudgeSummary:
    """FR-034 summary fields linked to a request or case; optional FR-101 mother-only extension (pass-through)."""

    summary_id: str
    evaluation_id: str
    link_to_request_or_case: str
    timestamp_utc: datetime
    recommendation: str
    proposed_action: dict[str, Any] | None
    reasoning_outline: str
    mother_only_reasoning_detail: str | None = None


_store: dict[str, JudgeSummary] = {}


def persist_summary(output: EvaluationOutput, link_to_request_or_case: str) -> JudgeSummary:
    """
    FR-034: persist recommendation, optional proposed action, reasoning outline, and evaluation timestamp;
    ``link_to_request_or_case`` binds the summary to the originating request or case id.
    """
    summary = JudgeSummary(
        summary_id=f"sum_{output.evaluation_id}",
        evaluation_id=output.evaluation_id,
        link_to_request_or_case=link_to_request_or_case,
        timestamp_utc=output.evaluated_at_utc,
        recommendation=output.recommendation,
        proposed_action=output.proposed_action,
        reasoning_outline=output.reasoning_summary,
        mother_only_reasoning_detail=output.mother_only_reasoning_detail,
    )
    _store[summary.summary_id] = summary
    return summary


def get_summary(summary_id: str) -> JudgeSummary | None:
    return _store.get(summary_id)


def _reset_judge_summaries_for_testing() -> None:
    _store.clear()
