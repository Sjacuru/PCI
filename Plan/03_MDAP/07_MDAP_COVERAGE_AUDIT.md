## MDAP — Coverage Audit (Across Approved Chunks)

### Inputs (Approved)
- `Plan/02_EPIC/EPIC.md` (canonical epic/user-story scope)
- `Plan/03_MDAP/00_MDAP_SCOPE_LOCK.md`
- `Plan/03_MDAP/01_MDAP_SKELETON.md`
- Chunks:
  - `Plan/03_MDAP/02_MDAP_CHUNK_A_CORE.md`
  - `Plan/03_MDAP/03_MDAP_CHUNK_B_SESSIONS.md`
  - `Plan/03_MDAP/04_MDAP_CHUNK_C_JUDGE.md`
  - `Plan/03_MDAP/05_MDAP_CHUNK_D_INTERFACE.md`
- `Plan/03_MDAP/06_MDAP_DEPENDENCIES.md`

---

## 1 — Epic-to-Module Coverage Matrix (All Epics)
Legend: ✅ covered in chunk module mapping • ⚠ covered but dependent on an **other** unresolved/open item or cross-chunk precondition (FR-019 / FR-101 policy items are **resolved** — see `MDAP.md` §6 / `CONTEXT.md`) • (Deferred) explicitly optional/deferred in EPIC/PRD

### EPIC-001 (Household & User Management)
| User Story | Modules | Status |
| --- | --- | --- |
| US-001-01 | MODULE-001-01 | ✅ |
| US-001-02 | MODULE-001-02 | ✅ |
| US-001-03 | MODULE-001-03 | ✅ |
| US-001-04 | MODULE-001-03 | ✅ |

### EPIC-002 (Scheduling & Time Allocation)
| User Story | Modules | Status |
| --- | --- | --- |
| US-002-01 | MODULE-002-01 | ✅ |
| US-002-02 | MODULE-002-02 | ✅ |
| US-002-03 | MODULE-002-03 | ✅ |
| US-002-04 | MODULE-002-03 | ✅ |

### EPIC-003 (Time Balance & Debt Management)
| User Story | Modules | Status |
| --- | --- | --- |
| US-003-01 | MODULE-003-01 | ✅ |
| US-003-02 | MODULE-003-02 | ✅ |
| US-003-03 | MODULE-003-02 | ✅ |
| US-003-04 | MODULE-003-03 | ✅ |
| US-003-05 | MODULE-003-03 | ✅ |
| US-003-06 | MODULE-003-03 | ✅ |

### EPIC-004 (Session Governance)
| User Story | Modules | Status |
| --- | --- | --- |
| US-004-01 | MODULE-004-01, MODULE-004-02 | ✅ |
| US-004-02 | MODULE-004-01, MODULE-004-02 | ⚠ (requires Judge + approval gating from Chunk C) |
| US-004-03 | MODULE-004-03 | ✅ |
| US-004-04 | MODULE-004-04 | ✅ |

### EPIC-005 (Child Time Requests & Case Management)
| User Story | Modules | Status |
| --- | --- | --- |
| US-005-01 | MODULE-005-01 | ✅ |
| US-005-02 | MODULE-005-02, MODULE-005-04 | ⚠ (depends on Chunk C Judge evaluation contracts) |
| US-005-03 | MODULE-005-03, MODULE-005-02 | ⚠ (submission depends on Chunk C; references depend on Chunk D taxonomy) |
| US-005-04 | MODULE-005-03 | ⚠ (Judge output scope depends on Chunk C evaluation envelope) |
| US-005-05 | MODULE-005-02 | ⚠ (execution gating depends on Chunk C FR-100 guard/approval) |
| US-005-06 | MODULE-005-04 | ⚠ (approval gate in Chunk C; logging linkage in Chunk D) |
| US-005-07 | MODULE-005-04 | ✅ |

### EPIC-006 (The Judge System)
| User Story | Modules | Status |
| --- | --- | --- |
| US-006-01 | MODULE-006-01 | ✅ |
| US-006-02 | MODULE-006-01 | ✅ |
| US-006-03 | MODULE-006-02, MODULE-006-03 | ✅ (FR-101 policy resolved: mother-only extended detail in MODULE-006-02/03; wiring/UI enforcement remains engineering work) |
| US-006-04 | MODULE-006-04, MODULE-010-02 | ✅ |
| US-006-05 | MODULE-006-02 | ✅ (same FR-101 resolution as US-006-03) |
| US-006-06 | MODULE-006-01, MODULE-010-01 | ✅ |
| US-006-07 | MODULE-006-03 | ✅ |

### EPIC-007 (Voice & Direct Command Interface)
| User Story | Modules | Status |
| --- | --- | --- |
| US-007-01 | MODULE-007-01, MODULE-007-02 | ⚠ (interpretation mechanism is deferred; contract is defined) |
| US-007-02 | MODULE-007-01 | ✅ |
| US-007-03 | MODULE-007-03 | ✅ |
| US-007-04 | MODULE-007-04 | ✅ |
| US-007-05 | MODULE-007-02 | ✅ |

### EPIC-008 (Observations & History)
| User Story | Modules | Status |
| --- | --- | --- |
| US-008-01 | MODULE-008-02 | ✅ |
| US-008-02 | MODULE-008-02 | ✅ (FR-019 policy resolved: child-view language filter at display; raw storage — see MODULE-008-02/009-02; lexicon/engine is engineering follow-up) |
| US-008-03 | MODULE-008-02 | ✅ |
| US-008-04 | MODULE-008-02 | ✅ |
| US-008-05 | MODULE-008-01 | ✅ |
| US-008-06 | MODULE-008-03 | ✅ |
| US-008-07 | MODULE-008-04 | ✅ |
| US-008-08 | MODULE-008-05 | ✅ |
| US-008-09 | MODULE-008-06 | ✅ |

### EPIC-009 (Child Views & Privacy)
| User Story | Modules | Status |
| --- | --- | --- |
| US-009-01 | MODULE-009-01 | ✅ |
| US-009-02 | MODULE-009-02 | ✅ (FR-019 presentation hook in MODULE-009-02; same follow-up as US-008-02) |
| US-009-03 | MODULE-009-03 | ✅ (Deferred/optional) |
| US-009-04 | MODULE-009-01 | ✅ |

### EPIC-010 (Rules, Decisions & Parent Authority)
| User Story | Modules | Status |
| --- | --- | --- |
| US-010-01 | MODULE-010-01 | ✅ |
| US-010-02 | MODULE-010-01 | ✅ |
| US-010-03 | MODULE-010-01 | ✅ |
| US-010-04 | MODULE-010-02 | ✅ |
| US-010-05 | MODULE-010-03 | ⚠ (requires logging linkage in Chunk D) |
| US-010-06 | MODULE-010-04 | ⚠ (depends on decision IDs from Chunk B and record types/logs in Chunk D) |
| US-010-07 | MODULE-010-02 | ✅ |
| US-010-08 | MODULE-010-04 | ⚠ (immutability/persistence enforcement is cross-cutting; no storage choice made) |
| US-010-09 | MODULE-010-04, MODULE-010-01 | ✅ |
| US-010-10 | MODULE-010-02 | ✅ |

---

## 2 — PRD-to-Module Traceability Notes (Where Needed)
Primary traceability is Epic → User Story → Module (above). Additional PRD notes for cross-cutting items flagged ⚠ in EPIC coverage matrix:

- **NFR-001 (persistence)** (⚠ in EPIC matrix): referenced by contracts that require durable record retrieval/logging but do not select storage technology:
  - MODULE-006-03 (Judge summaries), MODULE-008-02/03/04/05/06 (observations + logs + history contracts), MODULE-010-04 (reversal + immutability semantics)
- **NFR-002 (web-accessible UI)** (⚠ in EPIC matrix): represented as interface contracts (no UI tech selected):
  - MODULE-009-01 (child view contract), MODULE-008-06 (admin history contract), MODULE-007-01 (command intake contract)
- **NFR-004 (low-maintenance guidance)** (⚠ in EPIC matrix): reflected as “minimum modules / avoid complexity” guidance in EPIC-002 module design constraints (MODULE-002-01).

---

## 3 — Uncovered Epic Items
- No uncovered user stories are indicated by the per-epic coverage matrices in Chunks A–D.

---

## 4 — Partially Covered Epic Items (⚠) and Why
- **EPIC-004 / US-004-02**: depends on Judge evaluation + mother approval gating (Chunk C).
- **EPIC-005 / US-005-02..06**: depend on Judge evaluation contracts and/or approval gating (Chunk C) and/or taxonomy/logging surfaces (Chunk D).
- **EPIC-006 / US-006-03, US-006-05**: FR-101 **policy resolved** in implementation (`mother_only_reasoning_detail`, mother-only visibility guard). Remaining: populate field from Judge pipeline and enforce in UI/API.
- **EPIC-007 / US-007-01**: interpretation mechanism is not specified; only contracts are defined (no implementation details).
- **EPIC-008 / US-008-02** and **EPIC-009 / US-009-02**: FR-019 **policy resolved** (inadequate language excluded from kids’ view at display; raw on write). Remaining: implement concrete filter in `fr019_text_for_child_observation_display` path.
- **EPIC-010 / US-010-05, US-010-06, US-010-08**: depend on logging/history and cross-cutting persistence/immutability semantics (no tech selection made).

---

## 5 — Duplicated Module Ownership Risks (Cross-Chunk Seams)
No duplicate module IDs exist, but these seams require consistent contracts to avoid duplicated ownership:
- **Risk classification seam**: MODULE-004-04 (session action classification) vs MODULE-010-02 (approval gate) vs MODULE-007-04 (intent confirmation) — ensure a shared action_type taxonomy.
- **Decision seam**: MODULE-005-04 (decision record), MODULE-008-05 (decision logging), MODULE-010-04 (reversal linkage) — ensure one canonical decision_id and consistent linkage fields.
- **Judge summary seam**: MODULE-006-03 (summary) vs MODULE-008-06 (history) — ensure history “shape” aligns to FR-034 summary fields.

---

## 6 — Unresolved Assumptions / Thresholds Carried Forward
From `EPIC.md` `5A.3`:
- **Unresolved [ASSUMPTION] items**: None identified.
- **Unresolved [THRESHOLD NEEDED] items**: None identified.

FR-019 / FR-101 (formerly open): **resolved at policy level** in TCI implementation and planning — see `Plan/03_MDAP/MDAP.md` Section 6, `Plan/CONTEXT.md` `implementation_stakeholder_resolutions`, and module paths cited there. Coverage matrices above reflect ✅; residual work is mechanics, not undefined stakeholder intent.

