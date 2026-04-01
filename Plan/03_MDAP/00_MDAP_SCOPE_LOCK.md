## MDAP — Scope Lock & Decomposition Planning (Pre-MDAP Output)

### Scope Lock (Canonical Sources)
- **Immediate source for MDAP decomposition**: `Plan/02_EPIC/EPIC.md` (approved EPIC artifact)
- **Canonical scope ceiling**: `Plan/01_PRD/PRD.md` Section 1 + Section 4A `[PRD_HANDOFF_BLOCK]` (clarification + traceability only; no scope expansion)
- **Cross-phase constraints**: `Plan/CONTEXT.md` (hard constraints must be preserved)
- **Governance / gating**: `Plan/UNIVERSAL_PHASE_GATES.md`, `Plan/agents.md`, `Plan/PIPELINE.md`, `Plan/development.md`

### Canonical Epic Inventory (MDAP consumption)
From `EPIC.md` `5A.1`:
- EPIC-001: Household & User Management — Enable household admins to create, manage, and organize family user accounts
- EPIC-002: Scheduling & Time Allocation
- EPIC-003: Time Balance & Debt Management
- EPIC-004: Session Governance
- EPIC-005: Child Time Requests & Case Management
- EPIC-006: The Judge System
- EPIC-007: Voice & Direct Command Interface
- EPIC-008: Observations & History
- EPIC-009: Child Views & Privacy
- EPIC-010: Rules, Decisions & Parent Authority

### Canonical Epic-to-PRD Traceability Summary (as needed for MDAP)
Use `EPIC.md` `5A.2` coverage matrix as the traceability anchor.

Items marked ⚠ (require explicit MDAP module coverage planning, without choosing technology):
- NFR-001 (persistence) → EPIC-008 (⚠)
- NFR-002 (web-accessible UI) → EPIC-009 (⚠)
- NFR-004 (low-maintenance guidance) → EPIC-002 (⚠)

### Proposed MDAP Module Groups (scope-aligned; no architecture/stack)
These are **groupings** to organize module decomposition; module IDs are created during MDAP per-epic runs.
- **MG-01 Identity & Roles**: EPIC-001
- **MG-02 Scheduling & Calendar Rules**: EPIC-002
- **MG-03 Balance, Debt, Consumption**: EPIC-003
- **MG-04 Sessions & Stop-State Governance**: EPIC-004
- **MG-05 Requests, Cases, Decisions Flow**: EPIC-005
- **MG-06 Judge Evaluation & Summaries**: EPIC-006
- **MG-07 Command Intake (Voice + Direct), Interpretation, Clarification**: EPIC-007
- **MG-08 Observations, History, Audit Trail**: EPIC-008
- **MG-09 Child Views & Privacy Filters**: EPIC-009
- **MG-10 Household Rules & Authority Enforcement**: EPIC-010

### Proposed Decomposition / Action-Planning Groupings (for safe MDAP execution)
MDAP prompt processes **one Epic at a time**; group work to minimize cross-epic churn and to respect hard dependencies:
- **Group A (Foundation + Time model)**: EPIC-001, EPIC-002, EPIC-003
- **Group B (Operational governance)**: EPIC-004, EPIC-010
- **Group C (Request/Judge workflows)**: EPIC-005, EPIC-006
- **Group D (Interaction + visibility + history)**: EPIC-007, EPIC-008, EPIC-009

### Proposed MDAP Chunking Plan (safe generation)
Produce MDAP outputs as a sequence of **separate, per-epic** artifacts to avoid truncation and keep review gates tight:
- Chunk 01: EPIC-001 MDAP (modules + within-epic dependency map + coverage matrix + context update block)
- Chunk 02: EPIC-002 MDAP
- Chunk 03: EPIC-003 MDAP
- Chunk 04: EPIC-004 MDAP
- Chunk 05: EPIC-010 MDAP (authority + rules, supports Judge rule input)
- Chunk 06: EPIC-005 MDAP
- Chunk 07: EPIC-006 MDAP
- Chunk 08: EPIC-007 MDAP
- Chunk 09: EPIC-008 MDAP
- Chunk 10: EPIC-009 MDAP

After all Epics are processed, generate the Architecture handoff section referenced by the MDAP prompt (“6A — Phase Transition Note for Architecture”).

### Initial Dependencies / Risks (from EPIC artifact; no new assumptions)
From `EPIC.md` `5A.4`:

- **Hard blocking Epic dependencies**
  - EPIC-001 → EPIC-002: Child profiles exist before schedules can be defined
  - EPIC-002 → EPIC-003: Day-based schedule resolution required for daily availability and balance behavior
  - EPIC-003 → EPIC-004: Session governance depends on availability/balance/consumption concepts
  - EPIC-005 → EPIC-006: Requests/cases require Judge evaluation capabilities and stored summaries
  - EPIC-010 → EPIC-006: Judge requires household rules as input for decisions

- **Soft dependencies**
  - EPIC-008 ⟹ EPIC-005: History/record types support request/case auditability
  - EPIC-008 ⟹ EPIC-009: Child view privacy benefits from established record types and visibility rules

- **External dependencies (out of scope)**
  - None identified in EPIC artifact.

### Logical Conflicts / Ambiguity Affecting MDAP
From `EPIC.md` Open Questions (“Missing Information”) — **superseded for FR-019 / FR-101** by stakeholder decisions recorded in TCI and planning:
- **FR-019**: **Resolved** — child-facing display excludes inadequate language; raw storage on write. See `Plan/03_MDAP/MDAP.md` Section 6, `Plan/CONTEXT.md` `implementation_stakeholder_resolutions`, `MODULE-008-02`, `MODULE-009-02`.
- **FR-101**: **Resolved** — optional extended Judge detail for **mother only**. See same MDAP §6 / CONTEXT, `MODULE-006-02`, `MODULE-006-03`.

### MDAP Start Checklist (MDAP scope-lock gate)
Before finalizing module design (especially interfaces and acceptance-testability), resolve:
- [x] FR-019: Content-filter **policy** defined (implementation: lexicon/engine follow-up) — see consolidated `MDAP.md` §6
- [x] FR-101: Judge extended detail **policy** defined (mother-only field + visibility guard) — see consolidated `MDAP.md` §6

### Uncovered / At-Risk Areas for MDAP Completeness
- **No uncovered PRD IDs** are indicated in `EPIC.md` coverage matrix (no ✗ items).
- **At-risk (⚠) NFR coverage** requires explicit MDAP module mapping (without architecture decisions):
  - NFR-001 persistence (cross-cutting; will touch most module groups)
  - NFR-002 web UI (cross-cutting; must map to interface modules for admin + child)
  - NFR-004 low-maintenance guidance (cross-cutting; ensure module set remains minimal and avoids unnecessary operational complexity)

