"""
FILE: tests/tci/components/c04_sessions_stop_state/test_module_004_04.py
MODULE: MODULE-004-04 — Action Risk Classification Surface (Session-Related)
EPIC: EPIC-004 — Session Governance
RESPONSIBILITY: Unit tests for MODULE-004-04 acceptance criteria
EXPORTS: N/A
DEPENDS_ON: MODULE-004-04
ACCEPTANCE_CRITERIA:
  - [ ] The system classifies time adjustments and Judge-proposed actions as high-impact and requires mother approval before execution (FR-104).
  - [ ] The system classifies automatic session time consumption as low-risk and permits it to proceed without explicit mother approval step (FR-104).
HUMAN_REVIEW: No
"""

import unittest

from tci.components.c04_sessions_stop_state.module_004_04 import (
    SessionRelatedActionKind,
    action_type,
    classify_session_related_impact,
)
from tci.components.c07_governance_rules_authority.module_010_02 import ActionImpact


class Test_MODULE_004_04(unittest.TestCase):
    def test_fr104_automatic_consumption_low_risk(self) -> None:
        self.assertIs(action_type, SessionRelatedActionKind)
        imp = classify_session_related_impact(
            SessionRelatedActionKind.AUTOMATIC_SESSION_TIME_CONSUMPTION
        )
        self.assertEqual(imp, ActionImpact.LOW_RISK)

    def test_fr104_discretionary_and_judge_high_impact(self) -> None:
        self.assertEqual(
            classify_session_related_impact(
                SessionRelatedActionKind.DISCRETIONARY_TIME_ADJUSTMENT
            ),
            ActionImpact.HIGH_IMPACT,
        )
        self.assertEqual(
            classify_session_related_impact(
                SessionRelatedActionKind.JUDGE_PROPOSED_SESSION_OR_TIME_ACTION
            ),
            ActionImpact.HIGH_IMPACT,
        )


if __name__ == "__main__":
    unittest.main()
