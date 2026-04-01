
CONTEXT.md
# Pipeline traveling context — UPDATED PRD v1.1
# Written by: PRD phase (final)
# Read by: EPIC · MDAP · Architecture · Folder/File Structure

## TRAVELING_CONTEXT

scope_ceiling:
  "This PRD covers household-level tracking, rule-based session governance, 
   observation recording, request handling, Judge-assisted recommendations, 
   and visible decision history, and only those areas. Any requirement not 
   traceable to a stated user need or business goal in this document is out 
   of scope by default."

canonical_ids:
  FR: "FR-001 through FR-046, FR-098 through FR-105, FR-118"
  NFR: "NFR-001 through NFR-007"
  Total: "52 MUST, 5 SHOULD, 1 COULD, 1 WONT (59 total)"

hard_constraints:
  - "Single household only"
  - "Mother is final authority for high-impact actions; father is proxy"
  - "First version is administrative tracking/governance only"
  - "No direct device blocking; uses system-state enforcement (FR-045)"
  - "Voice command scope: mother-only in v1 (FR-103)"
  - "No multi-family support"
  - "No advanced analytics in v1"
  - "No advanced security/auth complexity in v1"
  - "Session hours: 9 AM to 9 PM allowed window"
  - "Time unit: HH:MM format (minutes internally, hours+minutes in display)"
  - "Week boundary: Monday–Sunday"
  - "Time consumption: Real-time 1:1 rate, no per-child multipliers"
  - "Balance update: Every 10 minutes during active session"
  - "Debt reset: Weekly (Monday start with full scheduled balance)"
  - "Unified time balance (gaming + screen time combined)"
  - "Child observations: Allowed (self + peer); FR-019: inadequate language must not appear in kids’ view at display time; full text still stored on write (see implementation_stakeholder_resolutions)"
  - "Judge scope: Broader than time (behavior, privileges, patterns)"
  - "FR-101: Extended Judge reasoning beyond FR-034-style summary may be stored and shown to the mother only (see implementation_stakeholder_resolutions)"
  - "Request escalation: Manual by admin, not automatic"

closed_oqs:
  OQ-001: "UNIFIED BALANCE (gaming + screen time combined)"
  OQ-002: "RULE-BASED RISK CLASSIFICATION"
  OQ-003: "MOTHER FINAL, FATHER PROXY"
  OQ-004: "CHILD OBSERVATIONS IN V1"
  OQ-005: "CONFIGURABLE VISIBILITY DEFERRED"
  OQ-006: "LOW-MAINTENANCE = DESIGN GUIDANCE"
  OQ-007: "CHILD-UNDERSTANDABLE = ROLE-FILTERED + HH:MM"

out_of_scope_summary:
  - "Multi-family support"
  - "Device/platform blocking integrations"
  - "Advanced analytics"
  - "Advanced security/compliance complexity"
  - "Father voice commands (mother-only in v1)"
  - "Unbounded natural-language action execution"
  - "Per-child or time-of-day consumption rate multipliers"
  - "Configurable observation visibility (deferred to v2)"
  - "Advanced usability or accessibility features beyond child-understandable views"

pipeline_stage:
  "PRD v1.1 COMPLETE — All clarifications resolved"
  "Next phase: EPIC decomposition (EPIC-001 through EPIC-010)"

epic_decomposition_planned:
  EPIC-001: "Household & User Management"
  EPIC-002: "Scheduling & Time Allocation"
  EPIC-003: "Time Balance & Debt Management"
  EPIC-004: "Session Governance"
  EPIC-005: "Child Time Requests & Case Management"
  EPIC-006: "The Judge System"
  EPIC-007: "Voice & Command Interface"
  EPIC-008: "Observations & History"
  EPIC-009: "Child Views & Privacy"
  EPIC-010: "Rules, Decisions & Parent Authority"

key_decisions:
  - "Judge is AI-based, configured with rules, can propose exact actions"
  - "All 6 voice command types supported (5 state-changing, 1 info query)"
  - "Success metrics are measurement approaches, not v1 launch gates"
  - "Child observations enabled (self + peer); FR-019 child-view language filter at display; raw storage preserved"
  - "FR-101: mother-only extended Judge detail permitted in implementation contracts"
  - "Mother always retains final veto; no 'unavailable' status tracking needed"

assumptions_validated: "ALL RESOLVED — No remaining assumptions flagged"

traceability:
  "Every FR is traced to source (user input or clarification)"
  "Every OQ is explicitly closed with rationale"
  "Every hard constraint is documented in context"
  "EPIC authors can reference this context for consistency"

# Stakeholder policy encoded in TCI implementation (supplements PRD wording; amend PRD if formal baseline must change)
implementation_stakeholder_resolutions:
  FR-019:
    decision: "Inadequate language is prevented in the children’s view at display time; observation text remains stored verbatim on write."
    modules:
      - "tci/components/c10_observations/module_008_02.py"
      - "tci/components/c11_child_views_privacy/module_009_02.py"
    planning_alignment: "Plan/03_MDAP/MDAP.md Section 6; Plan/04_Architecture/Architecture.md Section 7"
  FR-101:
    decision: "Optional extended Judge reasoning beyond FR-034-style summary: persisted and visible to the mother role only (not father or child)."
    modules:
      - "tci/components/c06_judge_system/module_006_02.py"
      - "tci/components/c06_judge_system/module_006_03.py"
    planning_alignment: "Plan/03_MDAP/MDAP.md Section 6; Plan/04_Architecture/Architecture.md Section 7"