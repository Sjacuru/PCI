## MDAP — Dependency Reconciliation (Across Approved Chunks)

### Inputs (Approved)
- `Plan/01_PRD/PRD.md` (scope ceiling + traceability only)
- `Plan/02_EPIC/EPIC.md` (canonical Epic dependencies + open questions)
- `Plan/03_MDAP/00_MDAP_SCOPE_LOCK.md`
- `Plan/03_MDAP/01_MDAP_SKELETON.md`
- MDAP chunks:
  - `Plan/03_MDAP/02_MDAP_CHUNK_A_CORE.md`
  - `Plan/03_MDAP/03_MDAP_CHUNK_B_SESSIONS.md`
  - `Plan/03_MDAP/04_MDAP_CHUNK_C_JUDGE.md`
  - `Plan/03_MDAP/05_MDAP_CHUNK_D_INTERFACE.md`
- `Plan/CONTEXT.md` (hard constraints)
- Governance: `Plan/UNIVERSAL_PHASE_GATES.md`, `Plan/agents.md`, `Plan/PIPELINE.md`, `Plan/development.md`, `Plan/README_PLAN.md`

---

## 1 — Hard Blocking Dependencies (Module-to-Module)
Hard = required precondition to define/execute downstream module contracts per EPIC `5A.4` and chunk module dependency tables.

### 1.1 Core chain (EPIC-001 → EPIC-002 → EPIC-003 → EPIC-004)
- **MODULE-002-01** depends on **MODULE-001-03** (child profiles required for schedule definition).
- **MODULE-003-01** depends on **MODULE-002-03** (daily availability depends on day resolution + carryover semantics).
- **MODULE-004-01** depends on **MODULE-002-03** and **MODULE-003-01** (session classification requires schedule/day + available time concepts).
- **MODULE-004-02** depends on **MODULE-004-01** and **MODULE-003-02** (lifecycle requires classification + consumption ledger semantics).
- **MODULE-004-03** depends on **MODULE-004-02** (stop-state enforcement requires lifecycle enforcement points).

### 1.2 Request/case → Judge chain (EPIC-005 → EPIC-006)
- **MODULE-005-02** depends on **MODULE-005-01** (request exists before evaluation trigger/linkage).
- **MODULE-005-04** depends on **MODULE-005-02** (Judge-before-decision constraint in Chunk B).
- **MODULE-006-03** depends on **MODULE-006-02** (summary linkage requires evaluation envelope output).
- **MODULE-006-02** depends on **MODULE-006-01** (evaluation requires input assembly contract).

### 1.3 Rules/authority → Judge chain (EPIC-010 → EPIC-006)
- **MODULE-006-01** depends on **MODULE-010-01** (rules are a required Judge input category per EPIC-006).
- **MODULE-006-02** depends on **MODULE-010-01** (rules included in evaluation input bundle).

### 1.4 Mother approval gating of Judge-proposed actions (FR-100; EPIC-006 + EPIC-010)
- **MODULE-006-04** depends on **MODULE-010-02** (no-autonomous-execution guard requires approval gate contract).

---

## 2 — Soft Dependencies (Module-to-Module)
Soft = improves auditability/consistency and is explicitly indicated as soft at Epic level (`EPIC.md` `5A.4`) or as “consumed by” without being a strict precondition.

### 2.1 History/record types supporting request/case auditability (EPIC-008 ⟹ EPIC-005)
- **MODULE-005-03** depends on **MODULE-008-01** as a referenced taxonomy for allowable case references (Chunk B notes: “record type taxonomy + history references”).
- **MODULE-008-05** consumes **MODULE-005-04** outputs (final decision logs link to request/case origin).

### 2.2 Record types supporting privacy filtering (EPIC-008 ⟹ EPIC-009)
- **MODULE-009-02** depends on **MODULE-008-01** and **MODULE-008-02** (privacy filter predicates require record taxonomy + observation record presence).

### 2.3 Command logging supporting Judge input and audit trail
- **MODULE-006-01** consumes **MODULE-008-03** outputs (command history is a Judge input category).

---

## 3 — External Dependencies (Out of Scope)
From `EPIC.md` `5A.4`, the Epic artifact lists:
- **External Dependencies**: None identified.

Note: This reconciliation does not introduce new external dependencies (per scope ceiling).

---

## 4 — Cross-Chunk Overlaps or Conflicts

### 4.1 Overlaps (same responsibility defined in multiple chunks)
No direct duplicate module IDs or duplicate module responsibilities were found across chunks:
- Chunk A: MODULE-001-01..03, MODULE-002-01..03, MODULE-003-01..03
- Chunk B: MODULE-004-01..04, MODULE-005-01..04
- Chunk C: MODULE-006-01..04, MODULE-010-01..04
- Chunk D: MODULE-007-01..04, MODULE-008-01..06, MODULE-009-01..03

### 4.2 Boundary pressure points (not a duplication, but a “shared seam” that can conflict later)
- **Risk classification surfaces**:
  - Chunk B defines **MODULE-004-04** (session-related action classification).
  - Chunk C **MODULE-010-02** and Chunk D **MODULE-007-04** consume “risk classification surfaces from other chunks.”
  - Potential conflict: if “action_type” taxonomy differs per domain, cross-module contracts may diverge. (No resolution here.)

- **Decision record vs decision logging vs reversal**:
  - Chunk B: **MODULE-005-04** records final decisions (domain decision record contract).
  - Chunk D: **MODULE-008-05** logs final decisions and links to origin (audit record).
  - Chunk C: **MODULE-010-04** defines reversal linkage semantics.
  - Potential conflict: deciding which identifier is canonical for “decision_id” and how reversal links propagate into logs. (No resolution here.)

- **Judge summary vs history retrieval**:
  - Chunk C: **MODULE-006-03** summary storage/linkage.
  - Chunk D: **MODULE-008-06** admin history contract depends on Judge summary retrieval.
  - Potential conflict: summary fields vs history record “shape” must remain consistent with FR-034. (No resolution here.)

---

## 5 — Circular Dependency Risks (Cross-Chunk)
Within-epic maps in each chunk are acyclic. Cross-chunk integration has potential cycle risks if contracts are implemented with mutual required calls rather than one-way data flow.

### 5.1 Candidate cycle: Decision ↔ History
- Chunk B decision recording (**MODULE-005-04**) is consumed by Chunk D decision logging (**MODULE-008-05**).
- If **MODULE-005-04** is later implemented to require history logging success as a precondition (not stated), it could form a cycle.  
**Risk**: medium (implementation-time); **current contract** does not enforce that direction.

### 5.2 Candidate cycle: Command routing ↔ Logging
- Chunk D command intake/mapping (**MODULE-007-01/02**) is consumed by command logging (**MODULE-008-03**), which is in turn consumed by Judge input assembly (**MODULE-006-01**), and command mapping includes “Judge request” routing (Chunk C).  
**Risk**: low-to-medium; avoid making “logging must complete before routing” a hard precondition unless required.

### 5.3 Candidate cycle: Judge ↔ Rules evolution ↔ Decision reversal visibility
- Chunk C Judge inputs require rules (**MODULE-010-01**), and reversals (**MODULE-010-04**) depend on decision records/logs (Chunks B/D), which are part of Judge input categories (prior decisions).  
**Risk**: medium; keep Judge inputs read-only and treat reversals as additional records rather than mutating prior decisions.

---

## 6 — Decomposition Issues (Formerly Open; FR-019 / FR-101)

### 6.1 FR-019 (EPIC-008 / EPIC-009 boundary) — **policy resolved**
- **MODULE-008-02** (storage/raw text) and **MODULE-009-02** (child-view display hook) remain the seam; stakeholder policy is encoded in TCI. See `Plan/03_MDAP/MDAP.md` Section 6 and `Plan/CONTEXT.md`.
- **Remaining**: implement concrete filtering in the MODULE-009-02 presentation path (not a policy unknown).

### 6.2 FR-101 (EPIC-006 boundary) — **policy resolved**
- **MODULE-006-02** / **MODULE-006-03** own `mother_only_reasoning_detail` plus mother-only visibility guard. No separate “reasoning trail” module unless PRD/MDAP is formally expanded.
- **Remaining**: populate extended detail from the Judge pipeline and enforce in UI/API.

