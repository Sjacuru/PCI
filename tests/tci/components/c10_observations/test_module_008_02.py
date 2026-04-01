"""
FILE: tests/tci/components/c10_observations/test_module_008_02.py
MODULE: MODULE-008-02 — Observation Logging Contract (Admin + Child; Free Text; Positive/Negative)
EPIC: EPIC-008 — Observations & History
RESPONSIBILITY: Unit tests for MODULE-008-02 acceptance criteria
EXPORTS: N/A
DEPENDS_ON: MODULE-008-02
ACCEPTANCE_CRITERIA:
  - [ ] An admin can create an observation linked to one child and save it (FR-018).
  - [ ] The observation includes text content, actor identity, date, and time (FR-018).
  - [ ] A child can save an observation about themselves or another child in the household (FR-019).
  - [ ] Child observations appear immediately in system history; heavy content may be filtered at display time per the PRD placeholder policy (FR-019).
  - [ ] Observation entries accept arbitrary text input (FR-020).
  - [ ] Saved observation text is persisted and retrievable in history (FR-020).
  - [ ] An observation can be stored with a positive or negative classification (FR-021).
  - [ ] Both positive and negative observations appear in child history views for admins (FR-021).
HUMAN_REVIEW: No — source module MODULE-008-02 is `HUMAN_REVIEW: No` (see `Plan/PIPELINE.md`).
"""

from __future__ import annotations

import unittest

from tci.components.c09_history_audit.module_008_01 import HistoryRecordType
from tci.components.c10_observations.module_008_02 import (
    FR019_CONTENT_FILTER_SCOPE_NOTE,
    FR019_DISPLAY_FILTER_NOTE,
    FR019_EFFECTIVE_POLICY_STATUS,
    FR019DisplayTimePolicyStatus,
    ObservationClassification,
    create_observation,
    fr019_child_authored_display_filter_active,
    fr019_stores_raw_child_text,
    observation_history_record_type,
)


class Test_MODULE_008_02(unittest.TestCase):
    def test_fr018_admin_observation_fields(self) -> None:
        o = create_observation(
            actor_id="a1",
            actor_kind="admin",
            subject_child_id="c1",
            text="hello",
            classification=ObservationClassification.POSITIVE,
        )
        self.assertEqual(o.actor_id, "a1")
        self.assertEqual(o.text, "hello")
        self.assertIsNotNone(o.recorded_at_utc)

    def test_fr019_stakeholder_child_view_language_policy(self) -> None:
        self.assertIn("FR-019", FR019_DISPLAY_FILTER_NOTE)
        self.assertIn("MODULE-009-02", FR019_CONTENT_FILTER_SCOPE_NOTE)
        self.assertIs(
            FR019_EFFECTIVE_POLICY_STATUS,
            FR019DisplayTimePolicyStatus.CHILD_VIEW_INADEQUATE_LANGUAGE_FILTERED,
        )
        self.assertTrue(fr019_child_authored_display_filter_active())
        self.assertTrue(fr019_stores_raw_child_text())

    def test_fr019_child_self_and_peer_observation(self) -> None:
        self_obs = create_observation(
            actor_id="c1",
            actor_kind="child",
            subject_child_id="c1",
            text="about me",
            classification=ObservationClassification.POSITIVE,
        )
        peer_obs = create_observation(
            actor_id="c1",
            actor_kind="child",
            subject_child_id="c2",
            text="about sibling",
            classification=ObservationClassification.NEGATIVE,
        )
        self.assertEqual(self_obs.subject_child_id, self_obs.actor_id)
        self.assertNotEqual(peer_obs.subject_child_id, peer_obs.actor_id)

    def test_fr019_write_path_does_not_mutate_text(self) -> None:
        raw = "Heavy words — saved verbatim; display filter is out of module scope."
        o = create_observation(
            actor_id="c1",
            actor_kind="child",
            subject_child_id="c1",
            text=raw,
            classification=ObservationClassification.NEGATIVE,
        )
        self.assertIs(o.text, raw)

    def test_fr020_arbitrary_text(self) -> None:
        o = create_observation(
            actor_id="c1",
            actor_kind="child",
            subject_child_id="c2",
            text="any\nunicode\t<script>",
            classification=ObservationClassification.NEGATIVE,
        )
        self.assertIn("script", o.text)

    def test_fr021_positive_negative(self) -> None:
        p = create_observation(
            actor_id="a",
            actor_kind="admin",
            subject_child_id="c",
            text="p",
            classification=ObservationClassification.POSITIVE,
        )
        n = create_observation(
            actor_id="a",
            actor_kind="admin",
            subject_child_id="c",
            text="n",
            classification=ObservationClassification.NEGATIVE,
        )
        self.assertNotEqual(p.classification, n.classification)

    def test_maps_to_module_008_01_taxonomy(self) -> None:
        admin_obs = create_observation(
            actor_id="a",
            actor_kind="admin",
            subject_child_id="c",
            text="t",
            classification=ObservationClassification.POSITIVE,
        )
        child_obs = create_observation(
            actor_id="c1",
            actor_kind="child",
            subject_child_id="c2",
            text="t",
            classification=ObservationClassification.POSITIVE,
        )
        self.assertEqual(
            observation_history_record_type(admin_obs),
            HistoryRecordType.OBSERVATION_ADMIN,
        )
        self.assertEqual(
            observation_history_record_type(child_obs),
            HistoryRecordType.OBSERVATION_CHILD,
        )
