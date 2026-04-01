## MDAP (Chunk B — Sessions: EPIC-004 + EPIC-005)

### Chunk Scope (Locked)
- **Included Epics**: EPIC-004, EPIC-005
- **Excluded Epics** (dependencies only; do not generate here): EPIC-001..003, EPIC-006..010
- **Immediate source**: `Plan/02_EPIC/EPIC.md`
- **Scope lock reference**: `Plan/03_MDAP/00_MDAP_SCOPE_LOCK.md`

### Gate / Constraint Note (No Architecture Decisions)
This chunk defines **module contracts and boundaries only**. Architectural boundaries, technology choices, and deployment topology are explicitly **out of scope** for this output.

---

## B1 — EPIC-004 Module Definitions
**Epic**: EPIC-004: Session Governance  
**Derived from**: FR-014, FR-015, FR-045, FR-104  
**Hard dependency (Epic-level)**: EPIC-003 → EPIC-004 (availability/balance/consumption concepts)

### MODULE-004-01: Session Request Classification (Normal vs Exceptional)
| Field | Value |
| --- | --- |
| Responsibility | Classify session requests deterministically as normal vs exceptional using schedule/day status, available time, and allowed hours (9:00 AM–9:00 PM). |
| User Stories | US-004-01, US-004-02 |
| Included Epic Coverage | EPIC-004 |
| Related PRD IDs | FR-014, FR-015 |
| Module Type | Domain Logic |
| Public Interface | Inputs: child_id; requested_start_time; requested_duration; date. Outputs: classification {normal, exceptional} + reason codes for any failing predicate. |
| Dependencies | Cross-Epic: Chunk A modules (schedule/day resolution + balance model). |
| Consumed By | MODULE-004-02 (session lifecycle); EPIC-006 Judge invocation (Chunk C) for exceptional requests. |
| Isolation Level | Testable with schedule/balance fixtures. |
| Parallel? | Yes (after Chunk A contracts exist) |
| Risk Level | Medium |
| Flag for Review | No |
| Cross-Epic Dep? | Yes — depends on Chunk A (EPIC-002/003 semantics). |

**Module boundaries / exclusions**
- **Owns**: the three predicate checks (scheduled day, sufficient time, allowed hours) and classification outputs.
- **Excludes**: how schedule/balance are computed (Chunk A), Judge evaluation (Chunk C), and approval execution (Chunk C / EPIC-010).

**Decomposition elements (no full action plan)**
- Define predicate result contract and reason codes to support auditability and later UI.

### MODULE-004-02: Session Lifecycle (Start/Stop) Contract
| Field | Value |
| --- | --- |
| Responsibility | Define session start/stop record semantics and ensure lifecycle events coordinate with consumption tracking. |
| User Stories | US-004-01, US-004-02 |
| Included Epic Coverage | EPIC-004 |
| Related PRD IDs | FR-014, FR-015 (start gating), FR-009 (consumption coupling; cross-epic) |
| Module Type | Domain Logic |
| Public Interface | Inputs: start_session(request_context); stop_session(child_id, timestamp). Outputs: session record state transitions; events/links for consumption ledger. |
| Dependencies | MODULE-004-01; Cross-Epic: consumption ledger semantics (Chunk A, EPIC-003). |
| Consumed By | MODULE-004-03 (stop-state enforcement); history logging (Chunk D, EPIC-008). |
| Isolation Level | Testable with lifecycle scenarios using logical time. |
| Parallel? | Yes (after MODULE-004-01 exists) |
| Risk Level | Medium |
| Flag for Review | No |
| Cross-Epic Dep? | Yes — depends on Chunk A consumption semantics. |

**Module boundaries / exclusions**
- **Owns**: session identity and lifecycle state transitions at the contract level.
- **Excludes**: timer implementation, device blocking, and approval UI.

**Decomposition elements**
- Define lifecycle states and required audit fields for session events.

### MODULE-004-03: Administrative Stop-State Enforcement
| Field | Value |
| --- | --- |
| Responsibility | Apply/clear an administrative stop state that prevents continuation or new session start without device blocking. |
| User Stories | US-004-03 |
| Included Epic Coverage | EPIC-004 |
| Related PRD IDs | FR-045 |
| Module Type | Domain Logic |
| Public Interface | Inputs: apply_stop(child_id, actor, reason?); clear_stop(child_id, actor). Outputs: stop-state status; enforcement result for any start/continue check. |
| Dependencies | MODULE-004-02; Cross-Epic: role predicates (Chunk A, EPIC-001). |
| Consumed By | MODULE-004-02 start/continue checks; child/admin views (Chunk D, EPIC-009) as status display input. |
| Isolation Level | Testable with stop/clear scenarios. |
| Parallel? | Yes (after MODULE-004-02 exists) |
| Risk Level | Low |
| Flag for Review | No |
| Cross-Epic Dep? | Yes — depends on roles (Chunk A). |

**Module boundaries / exclusions**
- **Owns**: stop state semantics and enforcement points at the domain-contract level.
- **Excludes**: external device integrations (explicitly out of scope).

**Decomposition elements**
- Define enforcement rule: stop-state active ⇒ block start, stop active sessions.

### MODULE-004-04: Action Risk Classification Surface (Session-Related)
| Field | Value |
| --- | --- |
| Responsibility | Surface session-related actions as high-impact vs low-risk per PRD classification to support downstream approval gates. |
| User Stories | US-004-04 |
| Included Epic Coverage | EPIC-004 |
| Related PRD IDs | FR-104 |
| Module Type | Utility |
| Public Interface | Inputs: action_type (session-related). Outputs: risk_classification {high-impact, low-risk} + rationale reference to FR-104. |
| Dependencies | None (within this chunk) |
| Consumed By | Approval gate module (Chunk C, EPIC-010) and command confirmation module (Chunk D, EPIC-007). |
| Isolation Level | Testable with static mapping tests. |
| Parallel? | Yes |
| Risk Level | Low |
| Flag for Review | No |
| Cross-Epic Dep? | Yes — consumed by Chunk C approval gate. |

**Module boundaries / exclusions**
- **Owns**: a deterministic mapping table for session-related actions only.
- **Excludes**: executing approvals, defining new action types, or changing PRD policy.

**Decomposition elements**
- Enumerate the session-related action types that must be classified, referencing FR-104 categories.

#### EPIC-004 Dependency Map (This Epic Only)
- MODULE-004-02 depends on MODULE-004-01
- MODULE-004-03 depends on MODULE-004-02

#### EPIC-004 Coverage Matrix
| User Story | Module IDs | Covered? |
| --- | --- | --- |
| US-004-01: Auto-approve normal session starts | MODULE-004-01, MODULE-004-02 | ✅ |
| US-004-02: Route exceptional sessions to Judge and hold for mother approval | MODULE-004-01, MODULE-004-02 | ✅ (Judge/approval are cross-chunk dependencies) |
| US-004-03: Administrative stop state enforcement | MODULE-004-03 | ✅ |
| US-004-04: Classify actions as high-impact vs low-risk | MODULE-004-04 | ✅ |

---

## B2 — EPIC-005 Module Definitions
**Epic**: EPIC-005: Child Time Requests & Case Management  
**Derived from**: FR-016, FR-017, FR-023, FR-028, FR-030, FR-037, FR-118  
**Hard dependency (Epic-level)**: EPIC-005 → EPIC-006 (Judge evaluation capability)  
**Soft dependency (Epic-level)**: EPIC-008 ⟹ EPIC-005 (auditability via record types/history; Chunk D)

### MODULE-005-01: Child Time Request Intake + Admin Review Queue Contract
| Field | Value |
| --- | --- |
| Responsibility | Accept child time requests and represent an admin-review queue entry with required fields and status lifecycle. |
| User Stories | US-005-01 |
| Included Epic Coverage | EPIC-005 |
| Related PRD IDs | FR-016 |
| Module Type | Domain Logic / Interface |
| Public Interface | Inputs: submit_request(child_id, requested_time_hhmm, timestamp). Outputs: request record with status; admin queue item containing timestamp, child identity, requested amount. |
| Dependencies | Cross-Epic: identity/roles (Chunk A). |
| Consumed By | MODULE-005-02 (Judge evaluation trigger); MODULE-005-04 (final decision recording); child views (Chunk D, EPIC-009). |
| Isolation Level | Testable with request submission scenarios. |
| Parallel? | Yes (after roles/child profiles exist) |
| Risk Level | Low |
| Flag for Review | No |
| Cross-Epic Dep? | Yes — depends on Chunk A. |

**Module boundaries / exclusions**
- **Owns**: request record + queue contract + status model.
- **Excludes**: Judge evaluation content generation (Chunk C) and approval authority enforcement (Chunk C / EPIC-010).

**Decomposition elements**
- Define request status states and required link fields to Judge summary and final decision.

### MODULE-005-02: Judge Evaluation Trigger + Linkage (Requests/Cases)
| Field | Value |
| --- | --- |
| Responsibility | Ensure each request/case generates a Judge evaluation entry before a final decision is recorded, and maintain linkage between request/case ↔ Judge evaluation summary. |
| User Stories | US-005-02, US-005-05 |
| Included Epic Coverage | EPIC-005 |
| Related PRD IDs | FR-017, FR-030 (and execution gating reference FR-100 is enforced in Chunk C) |
| Module Type | Integration |
| Public Interface | Inputs: request_id or case_id; evaluation_trigger. Outputs: evaluation_request record; linkage reference to Judge summary id. |
| Dependencies | Cross-Epic: Judge evaluation envelope + summary storage (Chunk C, EPIC-006). |
| Consumed By | MODULE-005-04 (decision gating: decision requires Judge evaluation exists). |
| Isolation Level | Testable with mocked Judge interface contract. |
| Parallel? | No (blocked until Chunk C Judge contracts exist) |
| Risk Level | Medium |
| Flag for Review | No |
| Cross-Epic Dep? | Yes — depends on Chunk C. |

**Module boundaries / exclusions**
- **Owns**: orchestration contract (“Judge evaluation must exist before decision”) and linkage semantics.
- **Excludes**: any AI/LLM behavior, reasoning detail level, and approval execution.

**Decomposition elements**
- Define “Judge evaluation exists” precondition for final decision record creation.

### MODULE-005-03: Case Construction + Submission Contract (Admin)
| Field | Value |
| --- | --- |
| Responsibility | Allow admins to create a case referencing relevant household information and submit it for Judge evaluation. |
| User Stories | US-005-03, US-005-04 |
| Included Epic Coverage | EPIC-005 |
| Related PRD IDs | FR-023, FR-028 |
| Module Type | Domain Logic / Interface |
| Public Interface | Inputs: create_case(references_to_records, summary_text, actor, timestamp); submit_case(case_id). Outputs: case record; Judge evaluation trigger request. |
| Dependencies | Cross-Epic: record type taxonomy + history references (Chunk D, EPIC-008); Judge trigger/linkage (MODULE-005-02). |
| Consumed By | MODULE-005-02 (Judge evaluation); MODULE-005-04 (final decision record). |
| Isolation Level | Testable with case creation scenarios using reference fixtures. |
| Parallel? | Yes (can define case contract before Judge exists; submission requires Judge contract) |
| Risk Level | Medium |
| Flag for Review | No |
| Cross-Epic Dep? | Yes — depends on Chunk D taxonomy contracts; depends on Chunk C for Judge submission behavior. |

**Module boundaries / exclusions**
- **Owns**: case record semantics and allowable reference types (observations, prior decisions, rules, time history, etc. as references).
- **Excludes**: defining which data is “best”; AI evaluation logic; persistence implementation.

**Decomposition elements**
- Define permitted reference/link types to satisfy FR-023 “references relevant household info” without duplicating other module scope.

### MODULE-005-04: Final Decision Recording + Manual Escalation Control
| Field | Value |
| --- | --- |
| Responsibility | Record final decisions for requests/cases with required fields/linkage, and enforce that denied requests do not auto-escalate unless explicitly escalated by an admin. |
| User Stories | US-005-06, US-005-07 |
| Included Epic Coverage | EPIC-005 |
| Related PRD IDs | FR-037, FR-118 (and downstream logging FR-043 in Chunk D) |
| Module Type | Domain Logic |
| Public Interface | Inputs: record_decision(target_id, state, actor, summary, timestamp); escalate_denied_request(request_id, actor). Outputs: decision record; escalation record/case link. |
| Dependencies | MODULE-005-01; MODULE-005-02 (precondition: Judge evaluation exists); Cross-Epic: approval gate (Chunk C, EPIC-010). |
| Consumed By | History logging (Chunk D, EPIC-008); child/admin views (Chunk D, EPIC-009 / EPIC-008). |
| Isolation Level | Testable with decision lifecycle fixtures. |
| Parallel? | No (depends on Judge existence constraint + approval gate integration) |
| Risk Level | Medium |
| Flag for Review | No |
| Cross-Epic Dep? | Yes — depends on Chunk C approval gate. |

**Module boundaries / exclusions**
- **Owns**: decision record semantics and linkage requirements for traceability.
- **Excludes**: mother authority enforcement details (Chunk C / EPIC-010), and UI presentation.

**Decomposition elements**
- Define required decision fields (state/actor/summary/timestamp) and linkage constraints to request/case + Judge summary.
- Define explicit escalation action that creates/links a case (no automatic escalation).

#### EPIC-005 Dependency Map (This Epic Only)
- MODULE-005-02 depends on MODULE-005-01 (requests/cases exist first)
- MODULE-005-03 depends on MODULE-005-02 for submission behavior
- MODULE-005-04 depends on MODULE-005-01 and MODULE-005-02 (Judge-before-decision constraint)

#### EPIC-005 Coverage Matrix
| User Story | Module IDs | Covered? |
| --- | --- | --- |
| US-005-01: Submit a child time request | MODULE-005-01 | ✅ |
| US-005-02: Judge evaluation before mother decision | MODULE-005-02, MODULE-005-04 | ✅ (Judge capability is cross-chunk dependency) |
| US-005-03: Admin submits a case to the Judge | MODULE-005-03, MODULE-005-02 | ✅ |
| US-005-04: Judge supports broader governance recommendations | MODULE-005-03 | ✅ (Judge output scope is cross-chunk dependency) |
| US-005-05: Judge may propose exact actions | MODULE-005-02 | ✅ (execution gating enforced in Chunk C) |
| US-005-06: Record final decisions for requests and cases | MODULE-005-04 | ✅ |
| US-005-07: Manual escalation only for denied requests | MODULE-005-04 | ✅ |

---

## B3 — Local Dependency Notes (Within Chunk B Only)
- EPIC-004 depends on **Chunk A** for schedule/balance/consumption semantics, and depends on **Chunk C** for Judge evaluation + mother approval gating on exceptional sessions.
- EPIC-005 depends on **Chunk C** for Judge evaluation contracts and approval gating, and depends on **Chunk D** for record-type taxonomy + audit/history surfaces.

## B4 — Open Questions (Chunk B Specific)
No chunk-local ambiguities were discovered for EPIC-004/005 beyond their explicit cross-chunk dependencies (Judge/approval in Chunk C; audit/history in Chunk D; schedule/balance in Chunk A).

