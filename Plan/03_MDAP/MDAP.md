## MDAP — Module Design & Action Planning (Consolidated Assembly)

### Scope / Inputs (Read-Only)
- **Immediate decomposition source**: `Plan/02_EPIC/EPIC.md` (approved EPIC artifact)
- **Scope ceiling + clarification only**: `Plan/01_PRD/PRD.md`
- **MDAP scope lock**: `Plan/03_MDAP/00_MDAP_SCOPE_LOCK.md`
- **Approved MDAP chunks (module definitions)**:
  - `Plan/03_MDAP/02_MDAP_CHUNK_A_CORE.md`
  - `Plan/03_MDAP/03_MDAP_CHUNK_B_SESSIONS.md`
  - `Plan/03_MDAP/04_MDAP_CHUNK_C_JUDGE.md`
  - `Plan/03_MDAP/05_MDAP_CHUNK_D_INTERFACE.md`
- **Dependency reconciliation**: `Plan/03_MDAP/06_MDAP_DEPENDENCIES.md`
- **Coverage audit**: `Plan/03_MDAP/07_MDAP_COVERAGE_AUDIT.md`
- **Hard constraints**: `Plan/CONTEXT.md`

### Constraints (MDAP-Bounded)
- This document consolidates **approved module contracts** only.
- No technology choices, architecture patterns, deployment topology, or folder structure decisions are introduced here.
- Canonical IDs (EPIC/US/FR/NFR/MODULE) are preserved.

---

## 1 — Final MDAP Consolidated Structure (Chunk-Backed)
- **Chunk A (Core)**: EPIC-001, EPIC-002, EPIC-003
- **Chunk B (Sessions)**: EPIC-004, EPIC-005
- **Chunk C (Judge + Governance)**: EPIC-006, EPIC-010
- **Chunk D (Interface + History + Privacy)**: EPIC-007, EPIC-008, EPIC-009

---

## 2 — Approved Module Definitions (Consolidated)
For full, approved module tables, see the chunk files listed above. This section provides the consolidated index (module name + epic).

### EPIC-001: Household & User Management
- MODULE-001-01: Household Boundary & Record Association
- MODULE-001-02: Role Model (Mother/Father/Child) + Permission Predicates
- MODULE-001-03: Child Profile Management

### EPIC-002: Scheduling & Time Allocation
- MODULE-002-01: Weekly Schedule Definition (Mon–Sun, HH:MM)
- MODULE-002-02: Schedule Replication / Active Pattern
- MODULE-002-03: Day Resolution + Within-Week Carryover Semantics

### EPIC-003: Time Balance & Debt Management
- MODULE-003-01: Time Balance View Model (Allowed vs Consumed, HH:MM)
- MODULE-003-02: Session Consumption Ledger Semantics (1:1, 10-minute updates, retroactive start)
- MODULE-003-03: Manual Adjustments + Negative Balance + Weekly Debt Reset Semantics

### EPIC-004: Session Governance
- MODULE-004-01: Session Request Classification (Normal vs Exceptional)
- MODULE-004-02: Session Lifecycle (Start/Stop) Contract
- MODULE-004-03: Administrative Stop-State Enforcement
- MODULE-004-04: Action Risk Classification Surface (Session-Related)

### EPIC-005: Child Time Requests & Case Management
- MODULE-005-01: Child Time Request Intake + Admin Review Queue Contract
- MODULE-005-02: Judge Evaluation Trigger + Linkage (Requests/Cases)
- MODULE-005-03: Case Construction + Submission Contract (Admin)
- MODULE-005-04: Final Decision Recording + Manual Escalation Control

### EPIC-006: The Judge System
- MODULE-006-01: Judge Input Assembly Contract (Seven Data Categories)
- MODULE-006-02: Judge Evaluation Envelope (Recommendation + Optional Proposed Action)
- MODULE-006-03: Judge Summary Storage + Linkage Contract
- MODULE-006-04: No-Autonomous-Execution Guard (Mother Approval Required)

### EPIC-007: Voice & Direct Command Interface
- MODULE-007-01: Command Intake Envelope (Voice + Direct)
- MODULE-007-02: Supported Command Type Mapping + Routing Contract
- MODULE-007-03: Clarification Contract (Unsupported/Ambiguous)
- MODULE-007-04: Intent Confirmation Contract (High-Impact vs Low-Risk)

### EPIC-008: Observations & History
- MODULE-008-01: Record Type Taxonomy Contract
- MODULE-008-02: Observation Logging Contract (Admin + Child; Free Text; Positive/Negative)
- MODULE-008-03: Command History Logging Contract
- MODULE-008-04: Time Change Logging Contract
- MODULE-008-05: Final Decision Logging Contract + Origin Linkage
- MODULE-008-06: Admin Child History View Contract (Across Record Types)

### EPIC-009: Child Views & Privacy
- MODULE-009-01: Child Status View Contract (Balance/Schedule/Requests/Decision Summaries)
- MODULE-009-02: Default Privacy Filter (Hide Raw Admin Observations)
- MODULE-009-03: Optional Visibility Configuration Contract (Deferred Capability)

### EPIC-010: Rules, Decisions & Parent Authority
- MODULE-010-01: Household Rules Registry + Retrieval Contract
- MODULE-010-02: Approval Gate + Authority Enforcement Contract (Mother Final, Father Proxy)
- MODULE-010-03: Low-Risk Auto-Execution Eligibility Contract
- MODULE-010-04: Decision Reversal Contract (Immutable History Preserved)

**Total modules**: 38 (EPIC-001: 3; EPIC-002: 3; EPIC-003: 3; EPIC-004: 4; EPIC-005: 4; EPIC-006: 4; EPIC-007: 4; EPIC-008: 6; EPIC-009: 3; EPIC-010: 4)

---

## 3 — Final Decomposition / Action-Planning Summary (No Full Action Plans)
This summary consolidates the “Decomposition elements” already defined in the approved chunks.

### Core time model
- **Household boundary + roles + child profiles**: MODULE-001-01..03
- **Weekly schedule + replication + day resolution + within-week carryover**: MODULE-002-01..03
- **Allowed/consumed balance model + consumption events (1:1, 10-minute updates, retroactive start) + manual adjustments + negative debt weekly reset**: MODULE-003-01..03

### Sessions
- **Normal vs exceptional classification (schedule/time/hours predicates)**: MODULE-004-01
- **Session lifecycle contract + link to consumption semantics**: MODULE-004-02
- **Stop-state enforcement (no device blocking)**: MODULE-004-03
- **Session-related risk classification surface**: MODULE-004-04

### Requests / cases / decisions
- **Child request intake + admin review queue contract**: MODULE-005-01
- **Judge-before-decision precondition + linkage to Judge summaries**: MODULE-005-02
- **Case construction using references to in-scope records**: MODULE-005-03
- **Final decision recording + manual escalation for denied requests**: MODULE-005-04

### Judge + governance
- **Judge input assembly across 7 data categories (read-only)**: MODULE-006-01
- **Evaluation envelope contract (recommendation + optional proposed action)**: MODULE-006-02
- **Judge summary storage + linkage contract (FR-034 fields)**: MODULE-006-03
- **No autonomous execution guard; mother approval gating**: MODULE-006-04 + MODULE-010-02
- **Household rules registry + retrieval**: MODULE-010-01
- **Approval gate + authority enforcement (mother final, father proxy/override)**: MODULE-010-02
- **Low-risk auto-execution eligibility contract**: MODULE-010-03
- **Decision reversal linkage contract (additive, immutable history preserved)**: MODULE-010-04

### Interface + history + privacy
- **Command intake + supported-type routing + clarification + intent confirmation contracts**: MODULE-007-01..04
- **Record taxonomy + observation logging + command/time/decision logging + admin history contract**: MODULE-008-01..06
- **Child status view contract + default privacy filter + optional visibility config (deferred)**: MODULE-009-01..03

---

## 4 — Final Dependency Summary
See `Plan/03_MDAP/06_MDAP_DEPENDENCIES.md` for the full reconciliation. Key hard/soft dependencies:

### Hard blocking (high level)
- EPIC-001 → EPIC-002 → EPIC-003 → EPIC-004
- EPIC-005 → EPIC-006
- EPIC-010 → EPIC-006
- FR-100 enforcement: MODULE-006-04 depends on MODULE-010-02

### Soft dependencies (high level)
- EPIC-008 ⟹ EPIC-005 (auditability via record types/logs)
- EPIC-008 ⟹ EPIC-009 (privacy filtering depends on record taxonomy/visibility predicates)

### External dependencies
- None identified in approved EPIC artifact (`EPIC.md` `5A.4`).

---

## 5 — Final Coverage Summary
See `Plan/03_MDAP/07_MDAP_COVERAGE_AUDIT.md` for the full matrix.

- **Uncovered Epic items**: none indicated by per-epic coverage matrices.
- **Partially covered items (⚠)**: driven by cross-chunk preconditions; FR-019 / FR-101 policy items in Section 6 are **resolved in implementation** (remaining work is engineering mechanics, not undefined policy).

---

## 6 — Open Issues Carried Forward (Blockers / Requires Human Decision)

### Resolved in implementation (stakeholder decision; TCI codebase)
These are **no longer open product unknowns** at the policy level; mechanics (e.g. lexicon for FR-019) may still be implemented incrementally.

- **FR-019 (child-facing observation text)**: Stakeholder decision — **inadequate language must not appear in the kids’ view** at display time; observation text remains stored raw on write. Encoded in **MODULE-008-02** (`tci/components/c10_observations/module_008_02.py`: `FR019DisplayTimePolicyStatus`, `fr019_child_authored_display_filter_active`, `fr019_stores_raw_child_text`) and **MODULE-009-02** (`tci/components/c11_child_views_privacy/module_009_02.py`: `fr019_text_for_child_observation_display`).

- **FR-101 (Judge reasoning beyond FR-034 summary)**: Stakeholder decision — the **mother** may see and persist **more than** the current summary-style fields; **father and child do not** receive that extended detail. Encoded in **MODULE-006-02** (`tci/components/c06_judge_system/module_006_02.py`: `mother_only_reasoning_detail` on `EvaluationOutput`, `fr101_may_see_mother_only_judge_detail`, `FR101ReasoningTrailPolicyStatus`) and **MODULE-006-03** (`tci/components/c06_judge_system/module_006_03.py`: `mother_only_reasoning_detail` on `JudgeSummary`, `persist_summary`).

Cross-chunk seam risks to keep consistent (no resolution here; carry forward):
- Risk classification seam: MODULE-004-04 ↔ MODULE-010-02 ↔ MODULE-007-04 (shared action_type taxonomy).
- Decision seam: MODULE-005-04 ↔ MODULE-008-05 ↔ MODULE-010-04 (canonical decision_id + linkage fields).
- Judge summary seam: MODULE-006-03 ↔ MODULE-008-06 (history record “shape” aligned to FR-034).

---

## 6A — Phase Transition Note for Architecture (MDAP → Architecture)
### Architecture-phase input package (what Architecture should consume)
- This consolidated MDAP (`Plan/03_MDAP/MDAP.md`)
- Approved chunks A–D (module contracts)
- Dependency reconciliation (`Plan/03_MDAP/06_MDAP_DEPENDENCIES.md`)
- Coverage audit (`Plan/03_MDAP/07_MDAP_COVERAGE_AUDIT.md`)
- Canonical constraints (`Plan/CONTEXT.md`)
- Open issues status and resolution decisions (FR-019 / FR-101: **resolved in implementation** — see Section 6)

### High-Risk Modules Flagged (from chunk outputs)
- MODULE-010-02 (Approval Gate + Authority Enforcement) — Flag for Review: Yes
- MODULE-006-02 (Judge Evaluation Envelope) — Flag for Review: Yes *(FR-101 policy boundary resolved in code; implementation discipline for execution/guardrails remains high-risk)*
- MODULE-006-04 (No-Autonomous-Execution Guard) — Flag for Review: Yes
- MODULE-007-02 (Supported Command Type Mapping + Routing) — Flag for Review: Yes

### Unresolved Assumptions / Thresholds Affecting MDAP
- Unresolved [ASSUMPTION] items: None identified (per EPIC `5A.3`)
- Unresolved [THRESHOLD NEEDED] items: None identified (per EPIC `5A.3`)

### Unresolved Decomposition Issues (Architecture must not “solve by choosing tech”)
- *(Former items FR-019 / FR-101: stakeholder decisions recorded in MODULE-008-02, MODULE-009-02, MODULE-006-02, MODULE-006-03 — see Section 6.)*

---

## [CONTEXT.MD_UPDATE] (Append-only Content for Module Registry)
```
[CONTEXT.MD_UPDATE]
## MDAP Module Registry

### EPIC-001 Modules:
- MODULE-001-01: Household Boundary & Record Association | Type: Domain Logic | Domain: Identity
- MODULE-001-02: Role Model (Mother/Father/Child) + Permission Predicates | Type: Domain Logic | Domain: Identity
- MODULE-001-03: Child Profile Management | Type: Domain Logic / Interface | Domain: Identity

### EPIC-002 Modules:
- MODULE-002-01: Weekly Schedule Definition (Mon–Sun, HH:MM) | Type: Domain Logic | Domain: Scheduling
- MODULE-002-02: Schedule Replication / Active Pattern | Type: Domain Logic | Domain: Scheduling
- MODULE-002-03: Day Resolution + Within-Week Carryover Semantics | Type: Domain Logic | Domain: Scheduling

### EPIC-003 Modules:
- MODULE-003-01: Time Balance View Model (Allowed vs Consumed, HH:MM) | Type: Domain Logic / Interface | Domain: Time Balance
- MODULE-003-02: Session Consumption Ledger Semantics (1:1, 10-minute updates, retroactive start) | Type: Domain Logic | Domain: Time Balance
- MODULE-003-03: Manual Adjustments + Negative Balance + Weekly Debt Reset Semantics | Type: Domain Logic | Domain: Time Balance

### EPIC-004 Modules:
- MODULE-004-01: Session Request Classification (Normal vs Exceptional) | Type: Domain Logic | Domain: Sessions
- MODULE-004-02: Session Lifecycle (Start/Stop) Contract | Type: Domain Logic | Domain: Sessions
- MODULE-004-03: Administrative Stop-State Enforcement | Type: Domain Logic | Domain: Sessions
- MODULE-004-04: Action Risk Classification Surface (Session-Related) | Type: Utility | Domain: Sessions

### EPIC-005 Modules:
- MODULE-005-01: Child Time Request Intake + Admin Review Queue Contract | Type: Domain Logic / Interface | Domain: Requests/Cases
- MODULE-005-02: Judge Evaluation Trigger + Linkage (Requests/Cases) | Type: Integration | Domain: Requests/Cases
- MODULE-005-03: Case Construction + Submission Contract (Admin) | Type: Domain Logic / Interface | Domain: Requests/Cases
- MODULE-005-04: Final Decision Recording + Manual Escalation Control | Type: Domain Logic | Domain: Requests/Cases

### EPIC-006 Modules:
- MODULE-006-01: Judge Input Assembly Contract (Seven Data Categories) | Type: Integration | Domain: Judge
- MODULE-006-02: Judge Evaluation Envelope (Recommendation + Optional Proposed Action) | Type: Domain Logic | Domain: Judge
- MODULE-006-03: Judge Summary Storage + Linkage Contract | Type: Domain Logic | Domain: Judge
- MODULE-006-04: No-Autonomous-Execution Guard (Mother Approval Required) | Type: Utility | Domain: Judge

### EPIC-007 Modules:
- MODULE-007-01: Command Intake Envelope (Voice + Direct) | Type: Interface | Domain: Commands
- MODULE-007-02: Supported Command Type Mapping + Routing Contract | Type: Domain Logic | Domain: Commands
- MODULE-007-03: Clarification Contract (Unsupported/Ambiguous) | Type: Utility | Domain: Commands
- MODULE-007-04: Intent Confirmation Contract (High-Impact vs Low-Risk) | Type: Utility | Domain: Commands

### EPIC-008 Modules:
- MODULE-008-01: Record Type Taxonomy Contract | Type: Utility | Domain: History
- MODULE-008-02: Observation Logging Contract (Admin + Child; Free Text; Positive/Negative) | Type: Domain Logic | Domain: Observations
- MODULE-008-03: Command History Logging Contract | Type: Domain Logic | Domain: History
- MODULE-008-04: Time Change Logging Contract | Type: Domain Logic | Domain: History
- MODULE-008-05: Final Decision Logging Contract + Origin Linkage | Type: Domain Logic | Domain: History
- MODULE-008-06: Admin Child History View Contract (Across Record Types) | Type: Interface | Domain: History

### EPIC-009 Modules:
- MODULE-009-01: Child Status View Contract (Balance/Schedule/Requests/Decision Summaries) | Type: Interface | Domain: Child Views
- MODULE-009-02: Default Privacy Filter (Hide Raw Admin Observations) | Type: Domain Logic | Domain: Child Views
- MODULE-009-03: Optional Visibility Configuration Contract (Deferred Capability) | Type: Utility | Domain: Child Views

### EPIC-010 Modules:
- MODULE-010-01: Household Rules Registry + Retrieval Contract | Type: Domain Logic | Domain: Governance
- MODULE-010-02: Approval Gate + Authority Enforcement Contract (Mother Final, Father Proxy) | Type: Domain Logic | Domain: Governance
- MODULE-010-03: Low-Risk Auto-Execution Eligibility Contract | Type: Utility | Domain: Governance
- MODULE-010-04: Decision Reversal Contract (Immutable History Preserved) | Type: Domain Logic | Domain: Governance

### Cross-Epic Dependencies (MDAP Consolidated):
- MODULE-002-01 depends on MODULE-001-03 (child profiles → schedules)
- MODULE-003-01 depends on MODULE-002-03 (day resolution → daily availability)
- MODULE-004-01 depends on MODULE-002-03 and MODULE-003-01 (schedule/balance → session classification)
- MODULE-004-02 depends on MODULE-003-02 (consumption ledger → session lifecycle coupling)
- MODULE-005-02 depends on MODULE-006-02 and MODULE-006-03 (Judge evaluation/summary → request/case flow gating)
- MODULE-006-01 depends on MODULE-010-01 (rules → Judge inputs)
- MODULE-006-04 depends on MODULE-010-02 (mother approval gate → no autonomous execution)
- MODULE-010-04 depends on MODULE-005-04 and MODULE-008-01 (decision record + taxonomy/log surfaces → reversal linkage)

### Total Modules So Far: 38 (EPIC-001: 3, EPIC-002: 3, EPIC-003: 3, EPIC-004: 4, EPIC-005: 4, EPIC-006: 4, EPIC-007: 4, EPIC-008: 6, EPIC-009: 3, EPIC-010: 4)

### High-Risk Modules Flagged:
- MODULE-010-02
- MODULE-006-02
- MODULE-006-04
- MODULE-007-02

### Unresolved Assumptions Affecting THIS Epic:
- None identified (per EPIC `5A.3`)

[/CONTEXT.MD_UPDATE]
```

