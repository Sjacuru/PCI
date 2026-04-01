## Architecture — Scope Lock & Readiness (Pre-Architecture Output)

### Scope Lock (Canonical Sources)
- **Immediate upstream scope**: `Plan/02_EPIC/EPIC.md` (approved EPIC artifact)
- **Direct decomposition source**: `Plan/03_MDAP/MDAP.md` (approved MDAP assembly; consolidated module contracts)
- **Supporting MDAP validation artifacts**:
  - `Plan/03_MDAP/06_MDAP_DEPENDENCIES.md`
  - `Plan/03_MDAP/07_MDAP_COVERAGE_AUDIT.md`
- **Hard constraints**: `Plan/CONTEXT.md`
- **Governance**: `Plan/UNIVERSAL_PHASE_GATES.md`, `Plan/agents.md`, `Plan/PIPELINE.md`, `Plan/development.md`, `Plan/README_PLAN.md`

### Architecture Phase Boundaries (This Document)
- This output is **not** the final architecture.
- It proposes **architecture style candidates** and **component groupings** only.
- It does not select technologies, frameworks, databases, hosting providers, or deployment topology.

---

## 1 — Input Completeness (PRD / EPIC / MDAP) for Architecture Readiness

### 1.1 PRD completeness (for Architecture consumption)
- PRD provides: scope ceiling, personas, FR/NFR list, key constraints (Mon–Sun boundary, HH:MM, 9 AM–9 PM window, mother final authority, no device blocking), and Judge constraints (no autonomous execution).
- Architecture-relevant PRD flags already known:
  - FR-019 includes a content-filter policy placeholder.
  - FR-101 has a clarification note regarding Judge reasoning trail detail level.

### 1.2 EPIC completeness (immediate upstream source)
- EPIC contains: EPIC-001..EPIC-010 with user stories, acceptance criteria, and the Phase Transition Note for MDAP (`5A.*`) including inter-epic dependencies and missing-info items.

### 1.3 MDAP completeness (direct decomposition source)
- `Plan/03_MDAP/MDAP.md` provides a consolidated module index across all Epics (38 modules) and an append-only `[CONTEXT.MD_UPDATE]` module registry block.
- MDAP has:
  - module definitions (via chunk files)
  - dependency reconciliation (`06_MDAP_DEPENDENCIES.md`)
  - coverage audit (`07_MDAP_COVERAGE_AUDIT.md`)

### 1.4 Architecture prompt file status
- The prompt file available in this repo is `Plan/04_Architecture/architecture_Prompt.md`.

---

## 2 — MDAP Module Registry Availability (for Architecture)

### 2.1 Module registry present
- The consolidated module registry is available in `Plan/03_MDAP/MDAP.md` under:
  - `## [CONTEXT.MD_UPDATE] (Append-only Content for Module Registry)`
  - containing `## MDAP Module Registry`

### 2.2 Module-to-domain mapping present
- Module-to-domain labels are provided inside the `[CONTEXT.MD_UPDATE]` registry block in `MDAP.md` (e.g., Domain: Identity / Scheduling / Time Balance / Sessions / Requests/Cases / Judge / Commands / History / Child Views / Governance).

---

## 3 — Architecture Style Candidates (Non-Final)
These are candidates only. Final selection belongs to the Architecture output and must be justified by PRD/NFRs and evidence if needed.

### Candidate A — Modular Monolith (Layered Web App)
- **Rationale**: scope is single household; NFR-004 emphasizes low-maintenance; no scaling thresholds are specified; cross-cutting audit/history favors a single, consistent transaction/logging boundary.

### Candidate B — Monolith + Internal Service Boundary for Judge (Still one deployable system)
- **Rationale**: Judge has distinct constraints (read-only data access categories; explicit non-autonomous execution; summary storage). Keeping it as a well-defined internal boundary can reduce coupling while avoiding distributed complexity.

### Candidate C — Minimal SOA (Two services: App Core + Judge Evaluator)
- **Rationale**: if the Judge evaluation execution environment needs isolation from core data stores, a separate service boundary may help; introduces operational complexity and must be justified against low-maintenance guidance.

---

## 4 — Proposed Component Groups (Derived from MDAP Modules)
Component groups are for Architecture decomposition; they are not folder structure decisions.

### CG-01 Identity & Household Boundary
- Modules: MODULE-001-01, MODULE-001-02, MODULE-001-03

### CG-02 Scheduling & Calendar Semantics
- Modules: MODULE-002-01, MODULE-002-02, MODULE-002-03

### CG-03 Time Balance & Consumption
- Modules: MODULE-003-01, MODULE-003-02, MODULE-003-03

### CG-04 Sessions & Stop-State Governance
- Modules: MODULE-004-01, MODULE-004-02, MODULE-004-03, MODULE-004-04

### CG-05 Requests, Cases, Decisions
- Modules: MODULE-005-01, MODULE-005-02, MODULE-005-03, MODULE-005-04

### CG-06 Judge System
- Modules: MODULE-006-01, MODULE-006-02, MODULE-006-03, MODULE-006-04

### CG-07 Governance: Rules + Authority + Reversals
- Modules: MODULE-010-01, MODULE-010-02, MODULE-010-03, MODULE-010-04

### CG-08 Commands (Voice + Direct)
- Modules: MODULE-007-01, MODULE-007-02, MODULE-007-03, MODULE-007-04

### CG-09 History & Audit Trail
- Modules: MODULE-008-01, MODULE-008-03, MODULE-008-04, MODULE-008-05, MODULE-008-06

### CG-10 Observations
- Modules: MODULE-008-02

### CG-11 Child Views & Privacy
- Modules: MODULE-009-01, MODULE-009-02, MODULE-009-03

---

## 5 — Initial Module-to-Component Mapping Summary (Traceable)
| Component Group | Modules |
| --- | --- |
| CG-01 Identity & Household Boundary | MODULE-001-01, MODULE-001-02, MODULE-001-03 |
| CG-02 Scheduling & Calendar Semantics | MODULE-002-01, MODULE-002-02, MODULE-002-03 |
| CG-03 Time Balance & Consumption | MODULE-003-01, MODULE-003-02, MODULE-003-03 |
| CG-04 Sessions & Stop-State Governance | MODULE-004-01, MODULE-004-02, MODULE-004-03, MODULE-004-04 |
| CG-05 Requests, Cases, Decisions | MODULE-005-01, MODULE-005-02, MODULE-005-03, MODULE-005-04 |
| CG-06 Judge System | MODULE-006-01, MODULE-006-02, MODULE-006-03, MODULE-006-04 |
| CG-07 Governance: Rules + Authority + Reversals | MODULE-010-01, MODULE-010-02, MODULE-010-03, MODULE-010-04 |
| CG-08 Commands (Voice + Direct) | MODULE-007-01, MODULE-007-02, MODULE-007-03, MODULE-007-04 |
| CG-09 History & Audit Trail | MODULE-008-01, MODULE-008-03, MODULE-008-04, MODULE-008-05, MODULE-008-06 |
| CG-10 Observations | MODULE-008-02 |
| CG-11 Child Views & Privacy | MODULE-009-01, MODULE-009-02, MODULE-009-03 |

---

## 6 — Architectural Risks & Unresolved Items Affecting Design

### 6.1 Mandatory flagged items (carry forward)
- **FR-019 / FR-101 (policy):** **Resolved in implementation (stakeholder).** FR-019: inadequate language excluded from **child-facing** display; raw storage preserved — see `tci/components/c10_observations/module_008_02.py`, `tci/components/c11_child_views_privacy/module_009_02.py`. FR-101: optional extended Judge detail **mother-only** — see `tci/components/c06_judge_system/module_006_02.py`, `tci/components/c06_judge_system/module_006_03.py`. **Remaining work:** concrete FR-019 filter engine; wiring Judge output into `mother_only_reasoning_detail`; UI enforcement.

### 6.2 Cross-cutting non-functional “partial” items (from EPIC coverage matrix)
- **NFR-001 persistence**: architecture must ensure durable storage/retrieval of all record types; do not assume a specific storage technology in this scope-lock.
- **NFR-002 web-accessible UI**: architecture must support browser-accessible UI for admin + child roles.
- **NFR-004 low-maintenance guidance**: architecture should minimize operational complexity unless justified by explicit requirements.

### 6.3 Circular dependency risks (carry forward)
From `06_MDAP_DEPENDENCIES.md`:
- Decision ↔ history coupling risk (avoid making logging a hard precondition for decision recording unless explicitly required).
- Command routing ↔ logging ↔ Judge input coupling risk (keep one-way data flow contracts where possible).

---

## 7 — Stakeholder-Dependent Items to Carry Into Architecture (Explicit)
- **FR-019**: define content-filter policy (testable behavior + scope of application across admin history vs child views).
- **FR-101**: define Judge reasoning trail detail level (summary-only vs summary+detail) and any visibility constraints for mother/child.

---

## 8 — Recommendation: One-Pass Architecture vs Split

### Recommended approach
- **Split Architecture output into 2–3 coherent passes** to reduce truncation and manage cross-cutting seams safely:
  - **Pass 1 (Core + Data + Time semantics)**: CG-01..CG-04 + CG-09 (Identity/Scheduling/Balance/Sessions/History).
  - **Pass 2 (Judge + Governance + Decisioning)**: CG-05..CG-07 (Requests/Cases/Judge/Governance).
  - **Pass 3 (Commands + Child Views + Privacy/Filtering)**: CG-08 + CG-10 + CG-11 (Commands/Observations/Child Views), incorporating **implemented** FR-019 / FR-101 contracts in MODULE-008-02, MODULE-009-02, MODULE-006-02, MODULE-006-03.

### Reason
- FR-019 / FR-101 policy boundaries are fixed in implementation; Pass 3 should align UI and services with those modules rather than re-deriving policy from scratch.
- Module count (38) and cross-cutting audit/history concerns increase the risk of an overlong one-pass architecture output.

