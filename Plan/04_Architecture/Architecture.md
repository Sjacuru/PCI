## Architecture — System Design (Derived from Approved PRD/EPIC/MDAP)

### Canonical Inputs (Read-Only)
- **PRD**: `Plan/01_PRD/PRD.md`
- **EPIC**: `Plan/02_EPIC/EPIC.md`
- **MDAP (direct basis for component mapping)**: `Plan/03_MDAP/MDAP.md`
- **MDAP validation**: `Plan/03_MDAP/06_MDAP_DEPENDENCIES.md`, `Plan/03_MDAP/07_MDAP_COVERAGE_AUDIT.md`
- **Hard constraints**: `Plan/CONTEXT.md`
 
Note:
- EPIC/MDAP validation artifacts reference `Plan/03_MDAP/02_MDAP_CHUNK_A_CORE.md`; that file was not present in this workspace at the time this architecture document was produced, so Chunk A validation was performed via `MDAP.md` (registry + consolidated dependencies) and the other available chunk artifacts (Chunks B–D).

### Architecture Scope Boundary
- Architecture defines **system style**, **component boundaries**, **contracts**, and **dependency direction** derived from MDAP modules.
- Architecture does **not** choose a technology stack, hosting provider, database product, or folder/file structure in this phase.

---

## 1 — Architectural Constraints (Canonical)
From PRD/CONTEXT (non-negotiables carried into architecture):
- **Single household** boundary for all records (FR-001).
- **Roles** mother/father/child; **mother final authority** for high-impact actions; father acts as proxy and can be overridden (FR-002, FR-105).
- **No direct device blocking**; stop-state enforcement is system-state only (FR-045).
- **Session hours window**: 9:00 AM–9:00 PM (FR-014/015; CONTEXT).
- **Time representation**: HH:MM display, minutes internally (CONTEXT).
- **Week boundary**: Monday–Sunday; carryover within week only; debt reset weekly (FR-007, FR-010, FR-013; CONTEXT).
- **Judge constraints**: read-only access to defined data categories; recommendations/proposed actions only; **no autonomous execution** (FR-029, FR-098..FR-102, FR-100).

---

## 2 — Selected System Style (Justified by Requirements)
### Style: Modular Monolith (Componentized Web Application)
**Rationale (requirement-driven):**
- Scope is a single household system with low-maintenance guidance (NFR-004).
- Strong cross-cutting audit/history requirements (FR-041..FR-044, NFR-005) benefit from consistent, centralized invariants and clear dependency direction without distributed complexity.
- No approved requirements establish scale thresholds that justify multi-service operational overhead.

Notes:
- “Modular monolith” here means **strict internal component boundaries and contracts**, not a claim about deployment topology.

---

## 3 — Component Model (Derived from MDAP Modules)
Components are grouped from MDAP module domains (MDAP registry in `MDAP.md`). Each component owns the listed modules’ contracts.

### C-01 Identity & Household Boundary
- **Modules**: MODULE-001-01, MODULE-001-02, MODULE-001-03
- **Primary responsibility**: household boundary, roles/permissions predicates, child profile management.

### C-02 Scheduling & Calendar Semantics
- **Modules**: MODULE-002-01, MODULE-002-02, MODULE-002-03
- **Primary responsibility**: weekly schedule definition, replication, date→day resolution, within-week carryover semantics.

### C-03 Time Balance & Consumption
- **Modules**: MODULE-003-01, MODULE-003-02, MODULE-003-03
- **Primary responsibility**: allowed/consumed balance model; consumption ledger semantics; adjustments; negative debt + weekly reset semantics.

### C-04 Sessions & Stop-State Governance
- **Modules**: MODULE-004-01, MODULE-004-02, MODULE-004-03, MODULE-004-04
- **Primary responsibility**: session classification; session lifecycle; stop-state; session action risk classification surface.

### C-05 Requests, Cases, Decisions
- **Modules**: MODULE-005-01, MODULE-005-02, MODULE-005-03, MODULE-005-04
- **Primary responsibility**: child request intake; case construction; Judge-before-decision linkage; final decision recording; manual escalation control.

### C-06 Judge System
- **Modules**: MODULE-006-01, MODULE-006-02, MODULE-006-03, MODULE-006-04
- **Primary responsibility**: assemble read-only inputs; evaluation envelope; summary storage/linkage; prevent autonomous execution (mother approval required).

### C-07 Governance (Rules, Authority, Reversals)
- **Modules**: MODULE-010-01, MODULE-010-02, MODULE-010-03, MODULE-010-04
- **Primary responsibility**: rules registry; approval/authority enforcement; low-risk eligibility contract; reversal contract with immutable history.

### C-08 Commands (Voice + Direct)
- **Modules**: MODULE-007-01, MODULE-007-02, MODULE-007-03, MODULE-007-04
- **Primary responsibility**: command intake envelope; supported-type routing; clarification; intent confirmation.

### C-09 History & Audit Trail
- **Modules**: MODULE-008-01, MODULE-008-03, MODULE-008-04, MODULE-008-05, MODULE-008-06
- **Primary responsibility**: record taxonomy; command/time/decision logs; admin history view.

### C-10 Observations
- **Modules**: MODULE-008-02
- **Primary responsibility**: observation logging (admin + child; free text; positive/negative); boundary impacted by FR-019.

### C-11 Child Views & Privacy
- **Modules**: MODULE-009-01, MODULE-009-02, MODULE-009-03
- **Primary responsibility**: child status view; default privacy filter; optional deferred visibility config.

---

## 4 — Component Dependency Direction (Component Graph)
Dependencies are derived from the MDAP consolidated cross-epic dependencies and the supporting dependency reconciliation.

### Direct dependencies (from MDAP consolidated dependencies)
- **C-02 depends on C-01**: MODULE-002-01 depends on MODULE-001-03 (child profiles → schedules)
- **C-03 depends on C-02**: MODULE-003-01 depends on MODULE-002-03 (day resolution → daily availability)
- **C-04 depends on C-02 and C-03**: MODULE-004-01 depends on MODULE-002-03 and MODULE-003-01 (schedule/balance → session classification)
- **C-04 depends on C-03 and C-04**: MODULE-004-02 depends on MODULE-004-01 and MODULE-003-02 (classification + consumption ledger → session lifecycle coupling)
- **C-04 depends on C-04**: MODULE-004-03 depends on MODULE-004-02 (stop-state enforcement requires lifecycle enforcement points)
- **C-05 depends on C-06**: MODULE-005-02 depends on MODULE-006-02 and MODULE-006-03 (Judge evaluation/summary → request/case flow gating)
- **C-05 depends on C-05**: MODULE-005-02 depends on MODULE-005-01 (request exists before evaluation trigger/linkage)
- **C-05 depends on C-05**: MODULE-005-04 depends on MODULE-005-02 (Judge-before-decision constraint)
- **C-06 depends on C-07**: MODULE-006-01 depends on MODULE-010-01 (rules → Judge inputs)
- **C-06 depends on C-06**: MODULE-006-02 depends on MODULE-006-01 (evaluation requires input assembly)
- **C-06 depends on C-06**: MODULE-006-03 depends on MODULE-006-02 (summary storage depends on evaluation envelope output)
- **C-06 depends on C-07**: MODULE-006-04 depends on MODULE-010-02 (mother approval gate → no autonomous execution)
- **C-07 depends on C-05 and C-09**: MODULE-010-04 depends on MODULE-005-04 and MODULE-008-01 (decision record + taxonomy/log surfaces → reversal linkage)
 
### Soft dependencies (from MDAP dependency reconciliation)
- **C-05 depends on C-09**: MODULE-005-03 depends on MODULE-008-01 (case references use record type taxonomy)
- **C-11 depends on C-09 and C-10**: MODULE-009-02 depends on MODULE-008-01 and MODULE-008-02 (privacy predicates require record taxonomy + observations)
- **C-06 depends on C-09**: MODULE-006-01 consumes MODULE-008-03 outputs (command history is a Judge input category)

### Cross-cutting (per module roles, one-way consumption guidance)
- **C-09 (History) is a sink**: it consumes events/records produced by other components; other components should not require C-09 as a precondition to produce their primary records.
- **C-11 (Child Views) is a read-model**: it consumes data products from C-02/C-03/C-05/C-06 and applies privacy filtering derived from C-10 and C-09 taxonomy.

---

## 5 — Contract Boundaries (What Each Component Exposes)
This section expresses boundaries without technology choices.

### C-01 Identity & Household Boundary
- **Exposes**: household association rules for records; role/permission predicates; child profile retrieval/update contract.
- **Consumes**: none (foundational).

### C-02 Scheduling & Calendar Semantics
- **Exposes**: weekly schedule definition/replication contract; date-to-day resolution contract; within-week carryover semantics contract.
- **Consumes**: child profile identifiers (C-01).

### C-03 Time Balance & Consumption
- **Exposes**: balance view model; ledger semantics for consumption; adjustment/debt/reset semantics.
- **Consumes**: day resolution semantics (C-02); session lifecycle events or ledger inputs (C-04/C-03 internal).

### C-04 Sessions & Stop-State Governance
- **Exposes**: session lifecycle start/stop contract; stop-state enforcement contract; session risk classification surface.
- **Consumes**: schedule/balance semantics (C-02/C-03).

### C-05 Requests, Cases, Decisions
- **Exposes**: request intake and admin queue contract; case construction contract; decision recording contract; escalation control contract.
- **Consumes**: Judge evaluation trigger/linkage contract (C-06) before finalization where required; identity/role predicates (C-01).

### C-06 Judge System
- **Exposes**: evaluation envelope contract (recommendation + optional proposed action); summary storage/linkage contract; no-autonomous-execution guard enforcement.
- **Consumes (read-only assembly)**: rules registry (C-07); relevant household records across scheduling/balance/sessions/requests/history/observations (C-01..C-05, C-09, C-10) as allowed by FR-029 “seven data categories”.

### C-07 Governance (Rules, Authority, Reversals)
- **Exposes**: rules retrieval contract; approval gate/authority enforcement contract; low-risk eligibility contract; decision reversal contract.
- **Consumes**: decision records (C-05); record taxonomy/log linkage (C-09) per MODULE-010-04 dependency.

### C-08 Commands
- **Exposes**: command intake envelope; routing contract to supported command types; clarification and intent-confirmation contracts.
- **Consumes**: role predicates and approval gating (C-01/C-07); underlying target component contracts depending on command type (e.g., schedule/time/session/decision operations).

### C-09 History & Audit Trail
- **Exposes**: record taxonomy; durable history retrieval for admin child history view; linkage between records and their origins.
- **Consumes**: primary records and action events from producer components.

### C-10 Observations
- **Exposes**: observation logging contract; observation retrieval contract subject to role/policy; positive/negative tagging semantics.
- **Consumes**: identity/role predicates (C-01); privacy policies (C-11 and FR-019 decision).

### C-11 Child Views & Privacy
- **Exposes**: child status view contract aggregating schedule/balance/requests/decision summaries; privacy filtering contract (default behavior plus deferred config).
- **Consumes**: read-model inputs from C-02/C-03/C-05/C-06; observation/history subsets from C-10/C-09 subject to privacy filtering.

---

## 6 — Data Ownership & Invariants (Technology-Agnostic)
### Ownership rules (who “owns” the truth)
- **Identity/roles/child profiles** are owned by **C-01**.
- **Schedules and day-resolution semantics** are owned by **C-02**.
- **Balance, ledger, and debt/reset semantics** are owned by **C-03**.
- **Session lifecycle/stop-state** is owned by **C-04**.
- **Requests/cases/decisions** are owned by **C-05**.
- **Judge evaluation envelopes and stored summaries** are owned by **C-06**.
- **Rules, approval gating, reversals** are owned by **C-07**.
- **Command envelopes and routing outcomes** are owned by **C-08**.
- **Audit/history representations and taxonomy** are owned by **C-09**.
- **Observations** are owned by **C-10**.
- **Child-facing aggregated view** is owned by **C-11** (derived data only; no new source-of-truth beyond C-01..C-10).

### Invariant themes enforced across components
- **Household boundary**: no record crosses household (C-01).
- **Mother authority / no autonomous execution**: any high-impact action requires the authority gate; Judge cannot execute autonomously (C-07, C-06).
- **Week/time semantics consistency**: all time calculations follow Monday–Sunday and HH:MM display with internal minutes (C-02/C-03).
- **Audit immutability principle**: reversals preserve immutable history and link to prior records (C-07/C-09).

---

## 7 — Architectural Risks & Open Decisions
### Risk hotspots (from MDAP high-risk modules + cross-cutting constraints)
- **C-07 Governance**: MODULE-010-02 authority enforcement is central to safety and correctness.
- **C-06 Judge System**: MODULE-006-02 evaluation envelope and MODULE-006-04 guard must remain strictly non-executing and gated.
- **C-08 Commands**: MODULE-007-02 routing is a high-coupling risk; must remain a thin dispatcher to component contracts.
- **Cross-cutting**: audit/history coupling (C-09) must not become a hard dependency that blocks primary record creation.

### STAKEHOLDER DECISIONS RESOLVED IN IMPLEMENTATION (FR-019 / FR-101)

1. **FR-019 — Child-facing observation language**
   - **Resolved (stakeholder):** Inadequate language must **not** appear in the **kids’** view at **display** time; full text remains **stored** on write.
   - **Modules / code:** `tci/components/c10_observations/module_008_02.py` (policy status, raw-storage contract, child-view filter gate); `tci/components/c11_child_views_privacy/module_009_02.py` (`fr019_text_for_child_observation_display` — central hook for lexicon/engine).
   - **Remaining engineering:** Implement the concrete filter (word list, service, or model) inside the MODULE-009-02 presentation path; do not change “store raw” semantics without a new decision.

2. **FR-101 — Judge reasoning beyond FR-034 summary**
   - **Resolved (stakeholder):** Extended reasoning may be **stored and shown to the mother only**; not father or child (`fr101_may_see_mother_only_judge_detail` + `PrimaryRole.MOTHER`).
   - **Modules / code:** `tci/components/c06_judge_system/module_006_02.py` (`EvaluationOutput.mother_only_reasoning_detail`, policy enums/helpers); `tci/components/c06_judge_system/module_006_03.py` (`JudgeSummary.mother_only_reasoning_detail`, `persist_summary`).
   - **Remaining engineering:** Populate `mother_only_reasoning_detail` from the Judge pipeline; enforce visibility in UI/API using the role guard.

### Additional open decisions (flagged, not silently resolved)
- **Privacy filter scope**: confirm whether “hide raw admin observations” applies only to child views or also to mixed-role history views in edge cases (orthogonal to FR-019 child-authored language filtering).
- **Judge input category boundaries**: confirm exact mapping of the “seven data categories” to component-owned data products (ties to FR-029/MDAP Judge Input Assembly Contract).
- **Low-risk auto-execution eligibility**: confirm which actions qualify as low-risk (MODULE-010-03) and whether any still require mother confirmation in specific contexts.

---

## 8 — Validation Against MDAP Coverage (Non-Expansive)
- This architecture is **derived from** the MDAP module registry (38 modules) and is intended to remain within that module scope (no new modules introduced).
- Component dependency direction is **based on** MDAP consolidated dependencies plus the MDAP dependency reconciliation notes.
- FR-019 and FR-101 are **resolved at the policy level** in the TCI implementation (stakeholder); see §7 “Stakeholder decisions resolved in implementation.” Architecture still must not invent storage/UI technology beyond those module contracts.

---

## [CONTEXT.MD_UPDATE]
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

[7A_PHASE_TRANSITION_NOTE]

### Components Ready for File Structuring:
1. C-01 Identity & Household Boundary: MODULE-001-01, MODULE-001-02, MODULE-001-03, Foundational identity/household/roles boundary, Medium
2. C-02 Scheduling & Calendar Semantics: MODULE-002-01, MODULE-002-02, MODULE-002-03, Canonical week/day schedule semantics, Medium
3. C-03 Time Balance & Consumption: MODULE-003-01, MODULE-003-02, MODULE-003-03, Balance + ledger + debt/reset semantics, Medium
4. C-04 Sessions & Stop-State Governance: MODULE-004-01, MODULE-004-02, MODULE-004-03, MODULE-004-04, Session lifecycle + stop-state enforcement, Medium
5. C-05 Requests, Cases, Decisions: MODULE-005-01, MODULE-005-02, MODULE-005-03, MODULE-005-04, Request/case flow and final decision recording, Medium
6. C-06 Judge System: MODULE-006-01, MODULE-006-02, MODULE-006-03, MODULE-006-04, Read-only evaluation + gated summary output, High
7. C-07 Governance: MODULE-010-01, MODULE-010-02, MODULE-010-03, MODULE-010-04, Rules + approval authority + reversal invariants, High
8. C-08 Commands: MODULE-007-01, MODULE-007-02, MODULE-007-03, MODULE-007-04, Command envelope intake + routing + confirmation, High
9. C-09 History & Audit Trail: MODULE-008-01, MODULE-008-03, MODULE-008-04, MODULE-008-05, MODULE-008-06, Taxonomy + immutable audit/history views, Medium
10. C-10 Observations: MODULE-008-02, Observation logging boundary (policy-driven display filtering), High
11. C-11 Child Views & Privacy: MODULE-009-01, MODULE-009-02, MODULE-009-03, Child-facing status views with privacy filtering, High

### Module-to-File Mapping Guidance:
Folder/file structure generation is explicitly deferred to the next phase (do not treat the below labels as a decided directory structure in this document):
- /frontend: TBD in file-structuring phase (candidate: MODULE-*-03 and other Interface-typed modules)
- /backend: TBD in file-structuring phase (candidate: MODULE-*-01, MODULE-*-02 and other Domain Logic / Integration-typed modules)
- /auth: TBD in file-structuring phase (candidate: MODULE-001-* as identity boundary)

### High-Risk Components (Implementation Review Before Coding):
- C-07 Governance: authority enforcement and irreversible history/reversal linkage correctness (MODULE-010-02, MODULE-010-04)
- C-06 Judge System: non-autonomous execution guard and summary/trace requirements (MODULE-006-02, MODULE-006-03, MODULE-006-04; FR-101 open)
- C-08 Commands: routing/confirmation contract can create accidental coupling and unsafe execution paths (MODULE-007-02, MODULE-007-04)
- C-10 Observations + C-11 Child Views: privacy/filtering boundary depends on FR-019 policy decision (MODULE-008-02, MODULE-009-02)

### Dependency Graph:
- C-02 Scheduling & Calendar Semantics depends on C-01 Identity & Household Boundary
- C-03 Time Balance & Consumption depends on C-02 Scheduling & Calendar Semantics
- C-04 Sessions & Stop-State Governance depends on C-02 Scheduling & Calendar Semantics and C-03 Time Balance & Consumption
- C-05 Requests, Cases, Decisions depends on C-06 Judge System
- C-06 Judge System depends on C-07 Governance
- C-07 Governance depends on C-05 Requests, Cases, Decisions and C-09 History & Audit Trail

[/7A_PHASE_TRANSITION_NOTE]
