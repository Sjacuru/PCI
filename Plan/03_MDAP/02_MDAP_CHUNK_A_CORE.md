## MDAP (Chunk A — Core Time Model: EPIC-001 + EPIC-002 + EPIC-003)

### Chunk Scope (Locked)
- **Included Epics**: EPIC-001 (Household & User Management), EPIC-002 (Scheduling & Time Allocation), EPIC-003 (Time Balance & Debt Management)
- **Excluded Epics** (dependencies only; do not define modules here): EPIC-004..010
- **Immediate source**: `Plan/02_EPIC/EPIC.md`
- **Supporting decomposition**: `Plan/03_MDAP/01_MDAP_SKELETON.md` (sections 4.1–4.3)
- **Scope lock reference**: `Plan/03_MDAP/00_MDAP_SCOPE_LOCK.md`
- **Hard constraints reference**: `Plan/CONTEXT.md`
- **Governance** (read-only for this artifact): `Plan/UNIVERSAL_PHASE_GATES.md`, `Plan/agents.md`, `Plan/PIPELINE.md`, `Plan/development.md`, `Plan/README_PLAN.md`

### Gate / Constraint Note (No Architecture Decisions)
This chunk defines **module contracts, boundaries, and traceability only**. It does **not** select frameworks, databases, persistence mechanisms, authentication, deployment topology, or UI technology. Those belong to the Architecture phase and approved folder structure, not to MDAP chunk text.

### Alignment With Consolidated MDAP + Dependencies
This chunk is referenced by:
- `Plan/03_MDAP/MDAP.md` (Chunk A index: EPIC-001..003)
- `Plan/03_MDAP/06_MDAP_DEPENDENCIES.md` (§1.1 core chain: MODULE-002-01 → MODULE-001-03; MODULE-003-01 → MODULE-002-03; downstream Chunk B consumes MODULE-002-03 + MODULE-003-01 + MODULE-003-02)
- `Plan/03_MDAP/07_MDAP_COVERAGE_AUDIT.md` (EPIC-001..003 user-story → module mapping)

---

## A0 — Chunk-Level Context (From CONTEXT.md + EPIC ⚠ Items)

### A0.1 Hard constraints that bound Chunk A contracts
From `Plan/CONTEXT.md` (non-exhaustive; must be preserved in module behavior descriptions):
- **Single household only**; no multi-family support (FR-001 family).
- **Week boundary: Monday–Sunday** (FR-007 / FR-010 / FR-013 family).
- **Time unit**: minutes internally, **HH:MM** in display (FR-005, FR-008, FR-011, FR-012).
- **Session allowed window**: **9:00 AM–9:00 PM** (feeds **Chunk B** classification; not re-specified here beyond traceability).
- **Consumption**: real-time **1:1** elapsed-to-consumed; **10-minute** logging cadence during active sessions (FR-009).
- **Debt reset**: weekly, **Monday** open with full scheduled balance semantics (FR-013; coordinated with MODULE-003-03).

### A0.2 NFR / coverage flags affecting EPIC-002
From `EPIC.md` `5A.2` / `00_MDAP_SCOPE_LOCK.md`:
- **NFR-004 (low-maintenance guidance)** is marked ⚠ for EPIC-002. MDAP interpretation: MODULE-002-01..03 should stay **minimal and operable**—avoid optional complexity in schedule/carryover contracts unless traceable to a PRD FR.

### A0.3 Cross-chunk FR items (not owned by Chunk A)
Per `Plan/03_MDAP/MDAP.md` §6 and `Plan/CONTEXT.md` `implementation_stakeholder_resolutions`:
- **FR-019** — scoped to Chunk D (observations / child views), **not** Chunk A; **policy resolved** in TCI (`MODULE-008-02`, `MODULE-009-02`).
- **FR-101** — scoped to Chunk C (Judge), **not** Chunk A; **policy resolved** in TCI (`MODULE-006-02`, `MODULE-006-03`).

---

## A1 — EPIC-001 Module Definitions
**Epic**: EPIC-001: Household & User Management  
**Derived from**: FR-001, FR-002, FR-003, FR-004  
**Hard dependency (Epic-level)**: None upstream. **Downstream**: EPIC-002 requires child profiles (EPIC-001 → EPIC-002).

### MODULE-001-01: Household Boundary & Record Association
| Field | Value |
| --- | --- |
| Responsibility | Enforce the **single-household** product scope and require every in-scope record to carry a canonical household identifier (FR-001). |
| User Stories | US-001-01 |
| Included Epic Coverage | EPIC-001 |
| Related PRD IDs | FR-001 |
| Module Type | Domain Logic |
| Public Interface | Inputs: record creation/envelope carrying `household_id` + `record_kind`. Outputs: validation success/failure; rejection of a second household boundary. |
| Dependencies | None (within MDAP). |
| Consumed By | MODULE-001-02 (role scope), MODULE-001-03 (profile scoping); all downstream modules that attach records to the household. |
| Isolation Level | Testable with record envelopes and negative “second household” attempts. |
| Parallel? | Yes (foundational) |
| Risk Level | Medium |
| Flag for Review | Yes — identity boundary |
| Cross-Epic Dep? | No |

**Module boundaries / exclusions**
- **Owns**: canonical household id / boundary rule; association predicate for scoped records.
- **Excludes**: authentication, storage technology, and role permission matrices (MODULE-001-02).

**Decomposition elements**
- Define canonical `household_id` constant or equivalent contract.
- Define `record_kind` enumeration or string taxonomy at the contract level (integration layers map to persistence).

---

### MODULE-001-02: Role Model (Mother/Father/Child) + Permission Predicates
| Field | Value |
| --- | --- |
| Responsibility | Represent **exactly one** primary role per user from {mother, father, child} and expose **permission predicates** for admin vs child surfaces (FR-002). |
| User Stories | US-001-02 |
| Included Epic Coverage | EPIC-001 |
| Related PRD IDs | FR-002 (and downstream authority rules in EPIC-010 consume analogous role semantics at integration time) |
| Module Type | Domain Logic |
| Public Interface | Inputs: `role`, optional `action_surface` / capability tag. Outputs: boolean predicates (e.g., may use admin-only surfaces; must block child from admin-only actions). |
| Dependencies | MODULE-001-01 (household boundary must exist for scoped user records). |
| Consumed By | MODULE-001-03 (who may edit profiles); Chunk B/C/D modules enforcing actor capabilities at contract boundaries. |
| Isolation Level | Testable with static role matrices. |
| Parallel? | Yes (after MODULE-001-01 contract exists) |
| Risk Level | Medium |
| Flag for Review | Yes — authority boundary |
| Cross-Epic Dep? | Yes — consumed by EPIC-010 flows (Chunk C) without duplicating approval execution. |

**Module boundaries / exclusions**
- **Owns**: role enum + admin/child separation predicates at the **domain-contract** level.
- **Excludes**: mother/father **approval execution** and override workflows (EPIC-010 / MODULE-010-02).

**Decomposition elements**
- Explicitly document string values for roles to align with downstream integration (avoid silent drift vs Chunk C `Role` enums at implementation time).

**Integration seam note**
- Chunk C (EPIC-010) defines **approval** contracts that reference **roles**. Chunk A owns the **identity role model**; implementation should map or unify role representations deliberately (planning does not mandate a shared type vs duplicate enums).

---

### MODULE-001-03: Child Profile Management
| Field | Value |
| --- | --- |
| Responsibility | Create/update **child profiles** (display fields + optional **picture reference**) scoped to the household (FR-003, FR-004). |
| User Stories | US-001-03, US-001-04 |
| Included Epic Coverage | EPIC-001 |
| Related PRD IDs | FR-003, FR-004 |
| Module Type | Domain Logic / Interface |
| Public Interface | Inputs: upsert profile (actor, child_id?, display fields, picture_ref?). Outputs: profile record; list/read for child listing. |
| Dependencies | MODULE-001-01; MODULE-001-02 (actor must be administrative role for create/edit). |
| Consumed By | MODULE-002-01..03 (schedules bind to `child_id`); history/views in Chunk D as read surfaces. |
| Isolation Level | Testable with in-memory fixtures; later Django models map to this contract. |
| Parallel? | Yes (after MODULE-001-02) |
| Risk Level | Medium |
| Flag for Review | Yes — identity boundary |
| Cross-Epic Dep? | Yes — blocks EPIC-002 until child exists. |

**Module boundaries / exclusions**
- **Owns**: child profile fields required for scheduling and household UX; picture **reference** (not storage technology).
- **Excludes**: schedule math (EPIC-002), privacy filtering of observations (EPIC-009).

**Decomposition elements**
- Define minimum profile fields needed for MODULE-002-01 to attach a schedule to a `child_id`.

#### EPIC-001 Dependency Map (This Epic Only)
- MODULE-001-02 depends on MODULE-001-01
- MODULE-001-03 depends on MODULE-001-01 and MODULE-001-02

#### EPIC-001 Coverage Matrix
| User Story | Module IDs | Covered? |
| --- | --- | --- |
| US-001-01: Single household boundary | MODULE-001-01 | ✅ |
| US-001-02: Role assignment and role-based behavior | MODULE-001-02 | ✅ |
| US-001-03: Create and edit child profiles | MODULE-001-03 | ✅ |
| US-001-04: Optional profile picture | MODULE-001-03 | ✅ |

---

## A2 — EPIC-002 Module Definitions
**Epic**: EPIC-002: Scheduling & Time Allocation  
**Derived from**: FR-005, FR-006, FR-007, FR-010  
**Hard dependency (Epic-level)**: EPIC-001 → EPIC-002 (child profiles exist before schedules).

### MODULE-002-01: Weekly Schedule Definition (Mon–Sun, HH:MM)
| Field | Value |
| --- | --- |
| Responsibility | Define a **per-child** weekly schedule: seven day slots **Mon–Sun**, stored as minutes internally with **HH:MM** display round-trip (FR-005). Respect Monday–Sunday week axis (FR-007). |
| User Stories | US-002-01 |
| Included Epic Coverage | EPIC-002 |
| Related PRD IDs | FR-005, FR-007 (week definition alignment), NFR-004 ⚠ (keep minimal) |
| Module Type | Domain Logic |
| Public Interface | Inputs: seven day values (HH:MM or minutes-per-day). Outputs: validated `WeeklySchedule` contract; formatting helpers. |
| Dependencies | MODULE-001-03 (`child_id` must exist before binding a schedule in integration layers). |
| Consumed By | MODULE-002-02, MODULE-002-03 |
| Isolation Level | Testable without persistence. |
| Parallel? | Yes (after child profile contract exists) |
| Risk Level | Low |
| Flag for Review | No |
| Cross-Epic Dep? | Yes — precondition for EPIC-003 daily allowance inputs. |

**Module boundaries / exclusions**
- **Owns**: schedule definition validation and display normalization for the week template.
- **Excludes**: consumed time, session lifecycle, and balance debt rules (EPIC-003).

**Decomposition elements**
- Fix **Monday=0 … Sunday=6** (or equivalent) as the canonical index order for the seven tuple.

---

### MODULE-002-02: Schedule Replication / Active Pattern
| Field | Value |
| --- | --- |
| Responsibility | Model an **active weekly pattern** effective from a calendar date until replaced; future dates resolve against the active pattern (FR-006). |
| User Stories | US-002-02 |
| Included Epic Coverage | EPIC-002 |
| Related PRD IDs | FR-006 |
| Module Type | Domain Logic |
| Public Interface | Inputs: activate pattern (`child_id`, `WeeklySchedule`, `effective_from`). Outputs: retrieval of active schedule for `(child_id, date)` when date ≥ effective_from. |
| Dependencies | MODULE-002-01 |
| Consumed By | MODULE-002-03 |
| Isolation Level | Testable with date fixtures. |
| Parallel? | Yes (after MODULE-002-01) |
| Risk Level | Low |
| Flag for Review | No |
| Cross-Epic Dep? | No |

**Module boundaries / exclusions**
- **Owns**: “which template is active now” semantics.
- **Excludes**: negative debt reset and consumed ledger (EPIC-003).

**Decomposition elements**
- Define replacement rules when a new pattern is activated (prior pattern ceases to apply from its replacement `effective_from`).

---

### MODULE-002-03: Day Resolution + Within-Week Carryover Semantics
| Field | Value |
| --- | --- |
| Responsibility | Map any **calendar date** to the correct **day-of-week** slot on the **Mon–Sun** week; compute **eligible carryover minutes** from day *D* to *D+1* **within the same week**; **no carry Sunday → Monday** (FR-007, FR-010). |
| User Stories | US-002-03, US-002-04 |
| Included Epic Coverage | EPIC-002 |
| Related PRD IDs | FR-007, FR-010 |
| Module Type | Domain Logic |
| Public Interface | Inputs: `date`, active weekly schedule for child. Outputs: `scheduled_minutes_for_date`; `monday_of_week_containing`; carryover eligibility function. |
| Dependencies | MODULE-002-02 |
| Consumed By | MODULE-003-01 (effective allowed minutes / display balance inputs); **Chunk B** MODULE-004-01 (scheduled-day predicate). |
| Isolation Level | Testable with constructed weeks spanning month boundaries. |
| Parallel? | Yes (after MODULE-002-02) |
| Risk Level | Medium |
| Flag for Review | No |
| Cross-Epic Dep? | Yes — hard input to EPIC-003 and EPIC-004 classification. |

**Module boundaries / exclusions**
- **Owns**: date→DOW resolution; within-week carryover **eligibility** math at the schedule layer.
- **Excludes**: applying carryover into **consumed** totals (EPIC-003 owns balance composition); exceptional session policy (Chunk B).

**Decomposition elements**
- Explicit Sunday boundary rule: carryover minutes from Sunday do not increase Monday’s allowance.

#### EPIC-002 Dependency Map (This Epic Only)
- MODULE-002-02 depends on MODULE-002-01
- MODULE-002-03 depends on MODULE-002-02  
**Cross-epic (from §1.1)**: MODULE-002-01 depends on MODULE-001-03.

#### EPIC-002 Coverage Matrix
| User Story | Module IDs | Covered? |
| --- | --- | --- |
| US-002-01: Define weekly schedule per child | MODULE-002-01 | ✅ |
| US-002-02: Replicate schedule forward | MODULE-002-02 | ✅ |
| US-002-03: Resolve dates using Mon–Sun week | MODULE-002-03 | ✅ |
| US-002-04: Carryover within week only | MODULE-002-03 | ✅ |

---

## A3 — EPIC-003 Module Definitions
**Epic**: EPIC-003: Time Balance & Debt Management  
**Derived from**: FR-008, FR-009, FR-011, FR-012, FR-013  
**Hard dependency (Epic-level)**: EPIC-002 → EPIC-003 (day resolution / schedule drives daily availability semantics).

### MODULE-003-01: Time Balance View Model (Allowed vs Consumed, HH:MM)
| Field | Value |
| --- | --- |
| Responsibility | Combine **schedule-derived allowance** (including within-week carryover composition), **consumed** minutes, and present **allowed/consumed/remaining** in **HH:MM**, including **negative** remaining representation (FR-008, FR-012 display coupling). |
| User Stories | US-003-01, US-003-05 (display negative debt as HH:MM) |
| Included Epic Coverage | EPIC-003 |
| Related PRD IDs | FR-008, FR-012 |
| Module Type | Domain Logic / Interface |
| Public Interface | Inputs: `child_id`, `date`, per-date consumed map, schedule resolution outputs from MODULE-002-03. Outputs: `BalanceView` (HH:MM strings) and/or minute totals for integration. |
| Dependencies | MODULE-002-03 |
| Consumed By | MODULE-003-02, MODULE-003-03; **Chunk B** MODULE-004-01 (remaining-time predicate). |
| Isolation Level | Testable with schedule + consumption fixtures. |
| Parallel? | Yes (after MODULE-002-03) |
| Risk Level | Medium |
| Flag for Review | No |
| Cross-Epic Dep? | Yes |

**Module boundaries / exclusions**
- **Owns**: **view composition** and formatting invariants for balance presentation.
- **Excludes**: session start authorization (Chunk B); Judge outputs.

**Decomposition elements**
- Define how “allowed for day” incorporates carry-in from prior day using MODULE-002-03 carryover eligibility (walk Mon→selected date within week).

---

### MODULE-003-02: Session Consumption Ledger Semantics (1:1, 10-minute updates, retroactive start)
| Field | Value |
| --- | --- |
| Responsibility | Maintain **one ledger stream per session**; **1:1** elapsed↔consumed minutes; log **10-minute** consumption ticks; support **retroactive start** timestamps (FR-009). |
| User Stories | US-003-02, US-003-03 |
| Included Epic Coverage | EPIC-003 |
| Related PRD IDs | FR-009 |
| Module Type | Domain Logic |
| Public Interface | Inputs: `session_id`, `start_utc`, tick timestamps. Outputs: cumulative consumed minutes; tick event records. |
| Dependencies | MODULE-003-01 (display/remaining may aggregate ledger outputs at integration boundary). |
| Consumed By | **Chunk B** MODULE-004-02 (session lifecycle ↔ consumption coupling). |
| Isolation Level | Testable with logical clocks. |
| Parallel? | Yes (after MODULE-003-01 contract exists) |
| Risk Level | Medium |
| Flag for Review | No |
| Cross-Epic Dep? | Yes |

**Module boundaries / exclusions**
- **Owns**: ledger event semantics and cadence contract.
- **Excludes**: whether a session **may** start (authorization/classification in Chunk B).

**Decomposition elements**
- Define idempotency / uniqueness expectation: **at most one** ledger per `session_id`.

---

### MODULE-003-03: Manual Adjustments + Negative Balance + Weekly Debt Reset Semantics
| Field | Value |
| --- | --- |
| Responsibility | Record **manual adjustments** with actor/reason/timestamp; allow **negative** net balances; apply **Monday** week-open **debt reset** semantics consistent with FR-013 (and “no cross-week carryover” alignment with FR-010/FR-013). |
| User Stories | US-003-04, US-003-05, US-003-06 |
| Included Epic Coverage | EPIC-003 |
| Related PRD IDs | FR-011, FR-012, FR-013 |
| Module Type | Domain Logic |
| Public Interface | Inputs: adjustment deltas (± minutes or HH:MM), actor, reason; calendar date for week-boundary evaluation. Outputs: adjustment audit records; post-adjustment net; reset helper result. |
| Dependencies | MODULE-003-01 |
| Consumed By | Admin workflows (Chunk D interfaces); may feed MODULE-003-01 aggregates at integration time. |
| Isolation Level | Testable with date + balance fixtures. |
| Parallel? | Yes (after MODULE-003-01) |
| Risk Level | Medium |
| Flag for Review | Yes — balance integrity |
| Cross-Epic Dep? | Soft — audit logging surfaces in Chunk D |

**Module boundaries / exclusions**
- **Owns**: adjustment audit envelope; negative balance arithmetic; week-boundary debt reset contract at domain level.
- **Excludes**: high-impact approval policy (EPIC-010) unless an adjustment is explicitly classified elsewhere as high-impact.

**Decomposition elements**
- Define precise reset semantics: erase prior-week **debt** without contradicting MODULE-002-03 Sunday carryover rules (schedule carryover ≠ debt carry across week).

#### EPIC-003 Dependency Map (This Epic Only)
- MODULE-003-02 depends on MODULE-003-01
- MODULE-003-03 depends on MODULE-003-01  
**Cross-epic (from §1.1)**: MODULE-003-01 depends on MODULE-002-03.

#### EPIC-003 Coverage Matrix
| User Story | Module IDs | Covered? |
| --- | --- | --- |
| US-003-01: View allowed and consumed time | MODULE-003-01 | ✅ |
| US-003-02: Deduct time during sessions + 10-minute updates | MODULE-003-02 | ✅ |
| US-003-03: Retroactive session start logging | MODULE-003-02 | ✅ |
| US-003-04: Manual adjustment with reason | MODULE-003-03 | ✅ |
| US-003-05: Negative balances visible | MODULE-003-01, MODULE-003-03 | ✅ |
| US-003-06: Weekly debt reconciliation | MODULE-003-03 | ✅ |

---

## A4 — Cross-Epic Chain (Chunk A Only) + Seam to Chunk B

### A4.1 Acyclic module chain within the core time model
```
MODULE-001-01 → MODULE-001-02 → MODULE-001-03
                      ↓
                MODULE-002-01 → MODULE-002-02 → MODULE-002-03
                                              ↓
                                        MODULE-003-01 → MODULE-003-02
                                                      ↘ MODULE-003-03
```

### A4.2 Downstream consumers (Chunk B — not specified here)
From `Plan/03_MDAP/06_MDAP_DEPENDENCIES.md` §1.1:
- **MODULE-004-01** depends on **MODULE-002-03** and **MODULE-003-01** (session classification predicates).
- **MODULE-004-02** depends on **MODULE-004-01** and **MODULE-003-02** (lifecycle ↔ consumption ledger).
- **MODULE-004-03** depends on **MODULE-004-02** (stop-state enforcement).

Chunk A modules must expose **stable, testable contracts** for those inputs (scheduled minutes, remaining availability, ledger registration).

---

## A5 — Approved Repository Mapping (Folder Structure)
Canonical paths per `Plan/05_FolderSutructure/Folder_Structure_v1_1.md` (component folders **C-01, C-02, C-03**):

| Module ID | Python module path | Tests path | Template (if Interface) |
| --- | --- | --- | --- |
| MODULE-001-01 | `tci/components/c01_identity_household/module_001_01.py` | `tests/tci/components/c01_identity_household/test_module_001_01.py` | — |
| MODULE-001-02 | `tci/components/c01_identity_household/module_001_02.py` | `tests/tci/components/c01_identity_household/test_module_001_02.py` | — |
| MODULE-001-03 | `tci/components/c01_identity_household/module_001_03.py` | `tests/tci/components/c01_identity_household/test_module_001_03.py` | `tci/templates/module_001_03.html` |
| MODULE-002-01 | `tci/components/c02_scheduling_calendar/module_002_01.py` | `tests/tci/components/c02_scheduling_calendar/test_module_002_01.py` | — |
| MODULE-002-02 | `tci/components/c02_scheduling_calendar/module_002_02.py` | `tests/tci/components/c02_scheduling_calendar/test_module_002_02.py` | — |
| MODULE-002-03 | `tci/components/c02_scheduling_calendar/module_002_03.py` | `tests/tci/components/c02_scheduling_calendar/test_module_002_03.py` | — |
| MODULE-003-01 | `tci/components/c03_time_balance_consumption/module_003_01.py` | `tests/tci/components/c03_time_balance_consumption/test_module_003_01.py` | `tci/templates/module_003_01.html` |
| MODULE-003-02 | `tci/components/c03_time_balance_consumption/module_003_02.py` | `tests/tci/components/c03_time_balance_consumption/test_module_003_02.py` | — |
| MODULE-003-03 | `tci/components/c03_time_balance_consumption/module_003_03.py` | `tests/tci/components/c03_time_balance_consumption/test_module_003_03.py` | — |

**Header discipline (implementation)**  
Each `module_*.py` should retain the standard banner: `FILE`, `MODULE`, `EPIC`, `RESPONSIBILITY`, `EXPORTS`, `DEPENDS_ON`, `ACCEPTANCE_CRITERIA`, `HUMAN_REVIEW` — aligned to this chunk and `Plan/development.md` naming/traceability rules.

---

## A6 — Implementation Status Note (Repository Snapshot)
This chunk is **normative for planning**. The live tree may lag during stub phases:
- **Expected**: `c01_identity_household`, `c02_scheduling_calendar`, `c03_time_balance_consumption` appear when **Phase 2 — Core Time Model** implementation is applied per folder structure.
- **Chunk B** modules under `c04_sessions_stop_state` may exist as **stubs** while Chunk A contracts are being implemented; their **DEPENDS_ON** headers must be reconciled with `06_MDAP_DEPENDENCIES.md` (MODULE-004-01 depends on Chunk A outputs, not on MODULE-004-02).

Implementers should treat **mismatches between stub headers and MDAP** as defects to fix during implementation passes, not as silent contract changes.

---

## A7 — Open Questions (Chunk A Specific)
- **None** from FR-019 / FR-101 for Chunk A (those FRs are resolved at repo level per MDAP §6 / CONTEXT; Chunk A modules do not own them).
- **NFR-001 persistence**: Chunk A contracts should remain persistable in principle, but storage mechanism is **Architecture**, not MDAP.

---

## A8 — Chunk Completion Checklist (Human Gate)
Before treating Chunk A as “approved for implementation baselines,” verify:
- [ ] Each EPIC-001..003 user story maps to at least one module row in §A1–A3 coverage matrices (matches `07_MDAP_COVERAGE_AUDIT.md`).
- [ ] §1.1 dependencies in `06_MDAP_DEPENDENCIES.md` remain satisfied by the module interfaces described here.
- [ ] No new FR/NFR IDs invented; all traceability cites existing PRD/EPIC IDs.
- [ ] No architecture/stack decisions were introduced in this document.
