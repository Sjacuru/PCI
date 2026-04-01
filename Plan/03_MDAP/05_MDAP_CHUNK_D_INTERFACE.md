## MDAP (Chunk D — Interface + History + Privacy: EPIC-007 + EPIC-008 + EPIC-009)

### Chunk Scope (Locked)
- **Included Epics**: EPIC-007, EPIC-008, EPIC-009
- **Excluded Epics** (dependencies only; do not generate here): EPIC-001..006, EPIC-010
- **Immediate source**: `Plan/02_EPIC/EPIC.md`
- **Scope lock reference**: `Plan/03_MDAP/00_MDAP_SCOPE_LOCK.md`

### Gate / Constraint Note (No Architecture Decisions)
This chunk defines **module contracts and boundaries only**. Architectural boundaries, technology choices, and deployment topology are explicitly **out of scope** for this output.

---

## D0 — Chunk-Level Information (Impacts This Chunk)
- **FR-019**: **Policy resolved** in implementation (`MODULE-008-02`, `MODULE-009-02`; see consolidated `Plan/03_MDAP/MDAP.md` §6 and `Plan/CONTEXT.md`). Chunk D contracts stand; engineering follow-up is the filter engine in the child-view display path.

---

## D1 — EPIC-007 Module Definitions (Voice + Direct Commands)
**Epic**: EPIC-007: Voice & Direct Command Interface  
**Derived from**: FR-024, FR-025, FR-026, FR-027, FR-103  

### MODULE-007-01: Command Intake Envelope (Voice + Direct)
| Field | Value |
| --- | --- |
| Responsibility | Accept commands via voice and direct entry and produce a normalized command submission envelope with actor, input mode, and timestamp. |
| User Stories | US-007-01, US-007-02 |
| Included Epic Coverage | EPIC-007 |
| Related PRD IDs | FR-024, FR-025 |
| Module Type | Interface |
| Public Interface | Inputs: raw_voice_input or raw_direct_input; actor_id; timestamp. Outputs: command_submission record. |
| Dependencies | Cross-Epic: role predicates (Chunk A; mother-only voice constraint); command history logging (EPIC-008 modules below). |
| Consumed By | MODULE-007-02 (interpretation); MODULE-008-03 (command log). |
| Isolation Level | Testable with input envelopes (no transcription tech assumed). |
| Parallel? | Yes |
| Risk Level | Medium |
| Flag for Review | No |
| Cross-Epic Dep? | Yes — depends on roles (Chunk A). |

**Module boundaries / exclusions**
- **Owns**: normalized input envelope and required metadata fields.
- **Excludes**: speech-to-text implementation choice and any AI model selection.

**Decomposition elements**
- Define envelope fields and invariants: actor, mode (voice/direct), raw input, timestamp.

### MODULE-007-02: Supported Command Type Mapping + Routing Contract
| Field | Value |
| --- | --- |
| Responsibility | Map a command submission to one of six PRD-defined command types and route to the correct domain handler contract. |
| User Stories | US-007-05 |
| Included Epic Coverage | EPIC-007 |
| Related PRD IDs | FR-103 |
| Module Type | Domain Logic |
| Public Interface | Inputs: command_submission. Outputs: {command_type, target_handler_contract, confidence/ambiguity markers}. |
| Dependencies | MODULE-007-01; Cross-Epic: handler contracts for time adjustment (Chunk A), observation log (EPIC-008), Judge request (Chunk C), request decision (Chunk B/C), session control (Chunk B), information query (cross-epic view contracts). |
| Consumed By | MODULE-007-03 (clarification), MODULE-007-04 (intent confirmation), history logging (EPIC-008). |
| Isolation Level | Testable with command-type fixtures (no NLP tech assumed). |
| Parallel? | Yes |
| Risk Level | High |
| Flag for Review | Yes |
| Cross-Epic Dep? | Yes |

**Module boundaries / exclusions**
- **Owns**: the six-type taxonomy and routing targets as contracts.
- **Excludes**: implementing the interpretation algorithm or NLP model choice.

**Decomposition elements**
- Define the supported command types exactly as PRD enumerates.
- Define routing outputs to downstream modules without duplicating their scope.

### MODULE-007-03: Clarification Contract (Unsupported/Ambiguous)
| Field | Value |
| --- | --- |
| Responsibility | Prevent execution of unsupported/ambiguous commands and return a clarification request with options. |
| User Stories | US-007-03 |
| Included Epic Coverage | EPIC-007 |
| Related PRD IDs | FR-026 |
| Module Type | Utility |
| Public Interface | Inputs: interpretation_result (ambiguous/unsupported). Outputs: clarification_request(options) and “no state change” invariant indicator. |
| Dependencies | MODULE-007-02 |
| Consumed By | Child/admin UI view contracts (EPIC-009) and command history logging (EPIC-008). |
| Isolation Level | Testable with ambiguity fixtures. |
| Parallel? | Yes |
| Risk Level | Medium |
| Flag for Review | No |
| Cross-Epic Dep? | Yes |

**Module boundaries / exclusions**
- **Owns**: clarification request schema and invariant that ambiguous commands do not execute.
- **Excludes**: UI display details.

**Decomposition elements**
- Define option list contract and logging linkage.

### MODULE-007-04: Intent Confirmation Contract (High-Impact vs Low-Risk)
| Field | Value |
| --- | --- |
| Responsibility | Require intent confirmation before finalizing high-impact actions; allow low-risk commands to proceed while still logging interpretation. |
| User Stories | US-007-04 |
| Included Epic Coverage | EPIC-007 |
| Related PRD IDs | FR-027 |
| Module Type | Utility |
| Public Interface | Inputs: interpretation_result; risk_classification; actor. Outputs: confirmation_required?; confirmation_prompt; proceed_allowed?. |
| Dependencies | Cross-Epic: risk classification surfaces (Chunk B sessions; Chunk A adjustments; other domains); approval gate (Chunk C / EPIC-010). |
| Consumed By | Downstream domain handlers (other chunks). |
| Isolation Level | Testable with classification fixtures. |
| Parallel? | Yes |
| Risk Level | Medium |
| Flag for Review | No |
| Cross-Epic Dep? | Yes |

**Module boundaries / exclusions**
- **Owns**: confirmation gating contract (no UI details).
- **Excludes**: approval execution itself (Chunk C).

**Decomposition elements**
- Define the confirmation record/linkage fields needed for auditability.

#### EPIC-007 Dependency Map (This Epic Only)
- MODULE-007-02 depends on MODULE-007-01
- MODULE-007-03 depends on MODULE-007-02

#### EPIC-007 Coverage Matrix
| User Story | Module IDs | Covered? |
| --- | --- | --- |
| US-007-01: Voice command interpretation to supported actions/queries | MODULE-007-01, MODULE-007-02 | ✅ (interpretation tech is deferred) |
| US-007-02: Direct command entry without voice | MODULE-007-01 | ✅ |
| US-007-03: Clarify unsupported or ambiguous voice commands | MODULE-007-03 | ✅ |
| US-007-04: Confirm interpreted intent for high-impact actions | MODULE-007-04 | ✅ |
| US-007-05: Support six PRD-defined command types | MODULE-007-02 | ✅ |

---

## D2 — EPIC-008 Module Definitions (Observations + History + Logging)
**Epic**: EPIC-008: Observations & History  
**Derived from**: FR-018, FR-019, FR-020, FR-021, FR-022, FR-041, FR-042, FR-043, FR-044  
**Cross-cutting**: NFR-001 persistence (⚠ from EPIC coverage matrix; do not select storage tech)

### MODULE-008-01: Record Type Taxonomy Contract
| Field | Value |
| --- | --- |
| Responsibility | Define and enforce distinct record types (observations, cases, Judge summaries, final decisions) and their identity/linkage rules for history. |
| User Stories | US-008-05 |
| Included Epic Coverage | EPIC-008 |
| Related PRD IDs | FR-022 |
| Module Type | Utility |
| Public Interface | Inputs: record_type; record_payload. Outputs: record identity fields + type markers required in history. |
| Dependencies | None (within this chunk) |
| Consumed By | Observation logging, decision logging, Judge summary linkage, admin/child history views. |
| Isolation Level | Testable with static taxonomy checks. |
| Parallel? | Yes |
| Risk Level | Low |
| Flag for Review | No |
| Cross-Epic Dep? | Yes — consumed broadly. |

**Module boundaries / exclusions**
- **Owns**: taxonomy and identity/linkage contract.
- **Excludes**: persistence implementation.

**Decomposition elements**
- Define type markers and cross-reference fields used to link records (request_id, case_id, decision_id, summary_id).

### MODULE-008-02: Observation Logging Contract (Admin + Child; Free Text; Positive/Negative)
| Field | Value |
| --- | --- |
| Responsibility | Create observation records for admin (linked to a child) and for child self/peer, with free-text and positive/negative classification, and required audit fields. |
| User Stories | US-008-01, US-008-02, US-008-03, US-008-04 |
| Included Epic Coverage | EPIC-008 |
| Related PRD IDs | FR-018, FR-019, FR-020, FR-021 |
| Module Type | Domain Logic |
| Public Interface | Inputs: create_observation(actor_id, subject_child_id, text, classification, timestamp). Outputs: observation record id + fields. |
| Dependencies | MODULE-008-01; Cross-Epic: roles/identity (Chunk A). |
| Consumed By | Admin history view (MODULE-008-06); child privacy filter (EPIC-009 modules); Judge input category (Chunk C). |
| Isolation Level | Testable with observation CRUD fixtures. |
| Parallel? | Yes |
| Risk Level | Medium |
| Flag for Review | No |
| Cross-Epic Dep? | Yes — affects child privacy boundary. |

**Module boundaries / exclusions**
- **Owns**: observation record schema and actor/subject rules.
- **Excludes**: implementing the concrete inadequate-language filter engine (policy and hook live in MODULE-009-02; storage contract here remains raw-on-write).

**Decomposition elements**
- Define: required audit fields (actor, date/time), text constraints, classification semantics.

### MODULE-008-03: Command History Logging Contract
| Field | Value |
| --- | --- |
| Responsibility | Log all submitted commands (voice or direct) with actor, input mode, timestamp, interpreted intent, and outcome state linkage. |
| User Stories | US-008-06 |
| Included Epic Coverage | EPIC-008 |
| Related PRD IDs | FR-041 |
| Module Type | Domain Logic |
| Public Interface | Inputs: command_submission; interpretation_result; outcome_link. Outputs: command_history record. |
| Dependencies | MODULE-008-01; Cross-Epic: command intake/interpretation (EPIC-007 modules). |
| Consumed By | Admin history view (MODULE-008-06); Judge input assembly (Chunk C). |
| Isolation Level | Testable with command logging fixtures. |
| Parallel? | Yes |
| Risk Level | Medium |
| Flag for Review | No |
| Cross-Epic Dep? | Yes |

**Module boundaries / exclusions**
- **Owns**: command log schema and required linkage fields.
- **Excludes**: interpretation algorithm and UI display.

### MODULE-008-04: Time Change Logging Contract
| Field | Value |
| --- | --- |
| Responsibility | Log all time changes with actor, reason, and timestamp and distinguish manual adjustments from automatic consumption logs. |
| User Stories | US-008-07 |
| Included Epic Coverage | EPIC-008 |
| Related PRD IDs | FR-042 |
| Module Type | Domain Logic |
| Public Interface | Inputs: time_change_event(type, actor, reason, amount_hhmm, timestamp, link_to_origin). Outputs: time_change record. |
| Dependencies | MODULE-008-01; Cross-Epic: manual adjustments and consumption events (Chunk A), session lifecycle (Chunk B). |
| Consumed By | Admin history view (MODULE-008-06); Judge input assembly (Chunk C). |
| Isolation Level | Testable with event fixtures. |
| Parallel? | Yes |
| Risk Level | Medium |
| Flag for Review | No |
| Cross-Epic Dep? | Yes |

### MODULE-008-05: Final Decision Logging Contract + Origin Linkage
| Field | Value |
| --- | --- |
| Responsibility | Log final decisions with summary, actor, timestamp and maintain cross-references to originating requests/cases. |
| User Stories | US-008-08 |
| Included Epic Coverage | EPIC-008 |
| Related PRD IDs | FR-043 |
| Module Type | Domain Logic |
| Public Interface | Inputs: decision_record; origin_link(request_id/case_id); timestamp. Outputs: decision_log record. |
| Dependencies | MODULE-008-01; Cross-Epic: final decision recording (Chunk B / EPIC-005). |
| Consumed By | Admin history view (MODULE-008-06); child views (EPIC-009). |
| Isolation Level | Testable with linkage fixtures. |
| Parallel? | Yes |
| Risk Level | Medium |
| Flag for Review | No |
| Cross-Epic Dep? | Yes |

### MODULE-008-06: Admin Child History View Contract (Across Record Types)
| Field | Value |
| --- | --- |
| Responsibility | Provide an admin-visible child history view contract that returns time changes, observations, Judge summaries, and final decisions sorted by timestamp. |
| User Stories | US-008-09 |
| Included Epic Coverage | EPIC-008 |
| Related PRD IDs | FR-044 |
| Module Type | Interface |
| Public Interface | Inputs: admin_actor; child_id; filters. Outputs: ordered list of history records across the four types. |
| Dependencies | MODULE-008-01..05; Cross-Epic: Judge summary retrieval (Chunk C). |
| Consumed By | Admin UI (no UI tech selected). |
| Isolation Level | Testable with history aggregation fixtures. |
| Parallel? | Yes |
| Risk Level | Medium |
| Flag for Review | No |
| Cross-Epic Dep? | Yes |

**Module boundaries / exclusions**
- **Owns**: query/aggregation contract and ordering semantics.
- **Excludes**: UI component design and persistence technology.

#### EPIC-008 Dependency Map (This Epic Only)
- MODULE-008-02..06 depend on MODULE-008-01

#### EPIC-008 Coverage Matrix
| User Story | Module IDs | Covered? |
| --- | --- | --- |
| US-008-01: Admin creates observations linked to a child | MODULE-008-02 | ✅ |
| US-008-02: Child creates self/peer observations | MODULE-008-02 | ✅ (FR-019 policy resolved; filter mechanics in MODULE-009-02 path) |
| US-008-03: Observations stored as free text | MODULE-008-02 | ✅ |
| US-008-04: Positive and negative observation support | MODULE-008-02 | ✅ |
| US-008-05: Distinct record types for governance history | MODULE-008-01 | ✅ |
| US-008-06: Log all submitted commands | MODULE-008-03 | ✅ |
| US-008-07: Log all time changes | MODULE-008-04 | ✅ |
| US-008-08: Log final decisions and link to origin | MODULE-008-05 | ✅ |
| US-008-09: Admin-visible child history across record types | MODULE-008-06 | ✅ |

---

## D3 — EPIC-009 Module Definitions (Child Views + Privacy)
**Epic**: EPIC-009: Child Views & Privacy  
**Derived from**: FR-038, FR-039, FR-040, NFR-003  
**Cross-cutting**: NFR-002 web UI (⚠ from EPIC coverage matrix; no tech selection)

### MODULE-009-01: Child Status View Contract (Balance/Schedule/Requests/Decision Summaries)
| Field | Value |
| --- | --- |
| Responsibility | Define the child-visible data contract for remaining time, schedule, submitted requests, and final decision summaries, using HH:MM and clear language constraints. |
| User Stories | US-009-01, US-009-04 |
| Included Epic Coverage | EPIC-009 |
| Related PRD IDs | FR-038, NFR-003 |
| Module Type | Interface |
| Public Interface | Inputs: child_actor; date range. Outputs: child status view dataset limited to allowed categories. |
| Dependencies | Cross-Epic: balance/schedule (Chunk A), requests/decisions (Chunk B), Judge summary (Chunk C), history (EPIC-008). |
| Consumed By | Child UI (no UI tech selected). |
| Isolation Level | Testable with role-filter fixtures. |
| Parallel? | Yes |
| Risk Level | Medium |
| Flag for Review | No |
| Cross-Epic Dep? | Yes |

**Module boundaries / exclusions**
- **Owns**: data contract and access constraints for child views.
- **Excludes**: UI implementation, localization decisions beyond HH:MM.

### MODULE-009-02: Default Privacy Filter (Hide Raw Admin Observations)
| Field | Value |
| --- | --- |
| Responsibility | Prevent child users from viewing raw admin observations by default; allow only child observations and final decision summaries per PRD. |
| User Stories | US-009-02 |
| Included Epic Coverage | EPIC-009 |
| Related PRD IDs | FR-039 |
| Module Type | Domain Logic |
| Public Interface | Inputs: child_actor; candidate_history_record. Outputs: visible? {yes/no} + reason. |
| Dependencies | Cross-Epic: record taxonomy + observations (EPIC-008); roles (Chunk A). |
| Consumed By | MODULE-009-01 child view dataset generation. |
| Isolation Level | Testable with record-type fixtures. |
| Parallel? | Yes |
| Risk Level | Medium |
| Flag for Review | No |
| Cross-Epic Dep? | Yes |

**Module boundaries / exclusions**
- **Owns**: the default visibility predicate contract.
- **Excludes**: optional configurability behavior (MODULE-009-03). FR-019 child-view presentation is implemented via shared policy with MODULE-008-02 (see MDAP §6 / CONTEXT).

### MODULE-009-03: Optional Visibility Configuration Contract (Deferred Capability)
| Field | Value |
| --- | --- |
| Responsibility | Define the configuration setting contract that could alter child visibility of observation-related records, without changing default v1 behavior unless explicitly enabled. |
| User Stories | US-009-03 |
| Included Epic Coverage | EPIC-009 |
| Related PRD IDs | FR-040 |
| Module Type | Utility |
| Public Interface | Inputs: visibility_setting changes. Outputs: configuration state and its effect on privacy filter predicates. |
| Dependencies | MODULE-009-02 |
| Consumed By | Child view construction if implemented later. |
| Isolation Level | Testable with config fixtures. |
| Parallel? | Yes |
| Risk Level | Low |
| Flag for Review | No |
| Cross-Epic Dep? | No |

#### EPIC-009 Dependency Map (This Epic Only)
- MODULE-009-02 feeds MODULE-009-01
- MODULE-009-03 (if implemented) modifies MODULE-009-02 predicate inputs

#### EPIC-009 Coverage Matrix
| User Story | Module IDs | Covered? |
| --- | --- | --- |
| US-009-01: Child views own status and decision summaries | MODULE-009-01 | ✅ |
| US-009-02: Hide raw admin observations from children by default | MODULE-009-02 | ✅ |
| US-009-03: Configurable visibility as an optional capability | MODULE-009-03 | ✅ (optional/deferred) |
| US-009-04: Child-understandable presentation constraints | MODULE-009-01 | ✅ |

---

## D4 — Local Dependency Notes (Within Chunk D Only)
- EPIC-007 command mapping/routing depends on domain handler contracts defined in other chunks (A/B/C) but must not duplicate them.
- EPIC-008 history surfaces depend on decision records (Chunk B) and Judge summaries (Chunk C).
- EPIC-009 child views depend on data produced by core time model (Chunk A) and request/decision/Judge summary records (Chunks B/C), plus record taxonomy/privacy predicates (this chunk).

## D5 — Open Questions (Chunk D Specific)
- **None for FR-019** — stakeholder policy and module boundaries are recorded in consolidated `MDAP.md` §6 and `CONTEXT.md` (child-facing inadequate-language filter; raw storage in MODULE-008-02).

