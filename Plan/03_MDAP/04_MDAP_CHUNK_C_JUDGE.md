## MDAP (Chunk C — Judge + Governance: EPIC-006 + EPIC-010)

### Chunk Scope (Locked)
- **Included Epics**: EPIC-006, EPIC-010
- **Excluded Epics** (dependencies only; do not generate here): EPIC-001..005, EPIC-007..009
- **Immediate source**: `Plan/02_EPIC/EPIC.md`
- **Scope lock reference**: `Plan/03_MDAP/00_MDAP_SCOPE_LOCK.md`

### Gate / Constraint Note (No Architecture Decisions)
This chunk defines **module contracts and boundaries only**. Architectural boundaries, technology choices, and deployment topology are explicitly **out of scope** for this output.

---

## C0 — Chunk-Level Information (Impacts This Chunk)
- **FR-101**: **Policy resolved** — extended Judge detail may be stored and shown **to the mother only** (`mother_only_reasoning_detail`, visibility guard in `MODULE-006-02`). See consolidated `Plan/03_MDAP/MDAP.md` §6 and `Plan/CONTEXT.md`.

---

## C1 — EPIC-010 Module Definitions (Rules + Authority + Decision Governance)
**Epic**: EPIC-010: Rules, Decisions & Parent Authority  
**Derived from**: FR-031, FR-032, FR-033, FR-035, FR-036, FR-046, FR-105, NFR-005, NFR-006, NFR-007  
**Hard dependency (Epic-level)**: EPIC-010 → EPIC-006 (Judge requires household rules as input)

### MODULE-010-01: Household Rules Registry + Retrieval Contract
| Field | Value |
| --- | --- |
| Responsibility | Store and retrieve household rules, including severity organization and reward/penalty rule types, as inputs to decision flows and Judge evaluations. |
| User Stories | US-010-01, US-010-02, US-010-03 |
| Included Epic Coverage | EPIC-010 |
| Related PRD IDs | FR-031, FR-032, FR-033 |
| Module Type | Domain Logic |
| Public Interface | Inputs: create/update rule(text, severity, type); query_rules(criteria). Outputs: rule set for consumption by Judge and admin review. |
| Dependencies | Cross-Epic: role predicates (Chunk A). |
| Consumed By | EPIC-006 Judge input assembly (MODULE-006-01); decision flows (Chunk B / EPIC-005; Chunk D history). |
| Isolation Level | Testable with rule CRUD fixtures. |
| Parallel? | Yes |
| Risk Level | Medium |
| Flag for Review | No |
| Cross-Epic Dep? | Yes — consumed by Chunk C Judge modules. |

**Module boundaries / exclusions**
- **Owns**: rule record semantics and retrieval contract.
- **Excludes**: natural language parsing/AI enforcement logic; UI representation; persistence technology.

**Decomposition elements (no full action plan)**
- Define rule fields required to represent “natural language rules” plus severity + reward/penalty classification, without defining implementation parsing.

### MODULE-010-02: Approval Gate + Authority Enforcement Contract (Mother Final, Father Proxy)
| Field | Value |
| --- | --- |
| Responsibility | Enforce that high-impact actions require explicit mother approval and that father actions are overrideable by mother with both decisions recorded. |
| User Stories | US-010-04, US-010-07 |
| Included Epic Coverage | EPIC-010 |
| Related PRD IDs | FR-035, FR-105 (and consumes risk classification definitions from FR-104) |
| Module Type | Domain Logic |
| Public Interface | Inputs: proposed_action(action_type, target, actor); approval_event(mother, approve/deny/modify, timestamp). Outputs: gated action decision; approval/override linkage contracts for history. |
| Dependencies | Cross-Epic: role predicates (Chunk A); risk classification surfaces (Chunk B for sessions; Chunk A for adjustments; other chunks as applicable). |
| Consumed By | EPIC-005 decision recording (Chunk B); EPIC-006 no-autonomous-execution guard (MODULE-006-04); command confirmation behavior (Chunk D). |
| Isolation Level | Testable with approval/override scenarios. |
| Parallel? | Yes |
| Risk Level | High |
| Flag for Review | Yes |
| Cross-Epic Dep? | Yes — governs actions produced in other chunks. |

**Module boundaries / exclusions**
- **Owns**: approval/override contract semantics and required audit linkages.
- **Excludes**: UI approval workflow screens; authentication/identity provider decisions.

**Decomposition elements**
- Define: what constitutes an approval event, what constitutes an override, and required linkage fields for traceability.

### MODULE-010-03: Low-Risk Auto-Execution Eligibility Contract
| Field | Value |
| --- | --- |
| Responsibility | Allow low-risk actions to proceed without explicit mother approval when they match pre-approved rule criteria, while ensuring audit linkage requirements are met. |
| User Stories | US-010-05 |
| Included Epic Coverage | EPIC-010 |
| Related PRD IDs | FR-036, FR-104 (risk categories; cross-epic) |
| Module Type | Utility |
| Public Interface | Inputs: candidate_action(action_type, context). Outputs: eligibility decision {auto-execute allowed, approval required} + reason. |
| Dependencies | MODULE-010-01 (rule availability); Cross-Epic: risk classification surfaces from other chunks. |
| Consumed By | Session consumption and other low-risk flows (Chunk A/B); history logging (Chunk D). |
| Isolation Level | Testable with deterministic eligibility fixtures. |
| Parallel? | Yes |
| Risk Level | Medium |
| Flag for Review | No |
| Cross-Epic Dep? | Yes |

**Module boundaries / exclusions**
- **Owns**: eligibility decision contract only (not actual execution mechanics).
- **Excludes**: defining new rules beyond PRD scope; implementing “automation engine” architecture.

**Decomposition elements**
- Define how eligibility decisions are recorded and linked for audit (fields only).

### MODULE-010-04: Decision Reversal Contract (Immutable History Preserved)
| Field | Value |
| --- | --- |
| Responsibility | Create reversal records linked to original decisions while preserving immutability (original remains; reversal is additive). |
| User Stories | US-010-06, US-010-08, US-010-09 |
| Included Epic Coverage | EPIC-010 |
| Related PRD IDs | FR-046, NFR-005, NFR-006 |
| Module Type | Domain Logic |
| Public Interface | Inputs: reverse_decision(original_decision_id, actor, reason, timestamp). Outputs: reversal record linked to original; visibility contract for history. |
| Dependencies | Cross-Epic: decision record semantics (Chunk B / EPIC-005) and history record types (Chunk D / EPIC-008). |
| Consumed By | Admin history views (Chunk D) and decision governance reviews. |
| Isolation Level | Testable with linkage fixtures. |
| Parallel? | Yes (as a contract; depends on decision IDs existing in practice) |
| Risk Level | Medium |
| Flag for Review | No |
| Cross-Epic Dep? | Yes — depends on other chunks for decision record storage surfaces. |

**Module boundaries / exclusions**
- **Owns**: reversal linkage contract and additive immutability semantics.
- **Excludes**: storage mechanism guaranteeing immutability (architecture concern); UI presentation.

**Decomposition elements**
- Define required linkage fields (original_decision_id, reversal_id, reason, actor, timestamp).

#### EPIC-010 Dependency Map (This Epic Only)
- MODULE-010-02 depends on MODULE-010-01 (rules available as governance input)
- MODULE-010-03 depends on MODULE-010-01 (rule criteria availability)

#### EPIC-010 Coverage Matrix
| User Story | Module IDs | Covered? |
| --- | --- | --- |
| US-010-01: Define household rules | MODULE-010-01 | ✅ |
| US-010-02: Organize rules by severity | MODULE-010-01 | ✅ |
| US-010-03: Support reward and penalty rules | MODULE-010-01 | ✅ |
| US-010-04: Require explicit mother approval for high-impact actions | MODULE-010-02 | ✅ |
| US-010-05: Auto-execute low-risk actions and log them | MODULE-010-03 | ✅ (logging is Chunk D dependency) |
| US-010-06: Reverse a recorded decision without deleting history | MODULE-010-04 | ✅ |
| US-010-07: Enforce mother final authority with father as proxy | MODULE-010-02 | ✅ |
| US-010-08: Preserve trusted immutable history | MODULE-010-04 | ✅ (persistence enforcement is cross-chunk/architecture) |
| US-010-09: Rules evolve without deleting prior decisions | MODULE-010-04, MODULE-010-01 | ✅ |
| US-010-10: No advanced security complexity required in v1 | MODULE-010-02 | ✅ (role-based governance; no additional security scope added) |

---

## C2 — EPIC-006 Module Definitions (The Judge System)
**Epic**: EPIC-006: The Judge System  
**Derived from**: FR-098, FR-099, FR-100, FR-101, FR-102, FR-029, FR-034  
**Hard dependency (Epic-level)**: EPIC-010 → EPIC-006 (rules as input)

### MODULE-006-01: Judge Input Assembly Contract (Seven Data Categories)
| Field | Value |
| --- | --- |
| Responsibility | Assemble the Judge’s read-only inputs across the seven PRD-defined data categories for each evaluation request. |
| User Stories | US-006-01, US-006-02 |
| Included Epic Coverage | EPIC-006 |
| Related PRD IDs | FR-098, FR-029 |
| Module Type | Integration |
| Public Interface | Inputs: evaluation_context(request_or_case_id). Outputs: input bundle containing schedules, balances, observations, prior decisions, rules, identities, command history. |
| Dependencies | MODULE-010-01 (rules); Cross-Epic: schedule/balance (Chunk A), observations/history (Chunk D), decisions (Chunk B), roles/identities (Chunk A), commands (Chunk D). |
| Consumed By | MODULE-006-02 (evaluation envelope) |
| Isolation Level | Testable with mocked data-category providers. |
| Parallel? | Yes (as contract definitions) |
| Risk Level | Medium |
| Flag for Review | No |
| Cross-Epic Dep? | Yes — integrates across all chunks. |

**Module boundaries / exclusions**
- **Owns**: the category list and read-only access contract (no write access to source categories).
- **Excludes**: how data is fetched (architecture), and any AI model selection.

**Decomposition elements**
- Define the exact seven categories as named in FR-029 and the read-only constraint.

### MODULE-006-02: Judge Evaluation Envelope (Recommendation + Optional Proposed Action)
| Field | Value |
| --- | --- |
| Responsibility | Define the evaluation request/response contract for Judge outputs: recommendation and optional proposed exact action (with parameters). |
| User Stories | US-006-03, US-006-05 |
| Included Epic Coverage | EPIC-006 |
| Related PRD IDs | FR-099, FR-101 |
| Module Type | Domain Logic |
| Public Interface | Inputs: evaluation_request(input_bundle, evaluation_type). Outputs: evaluation_output(recommendation, proposed_action?, reasoning_summary_stub). |
| Dependencies | MODULE-006-01; MODULE-010-01 (rules included in input bundle); Cross-Epic: request/case flows (Chunk B). |
| Consumed By | MODULE-006-03 (summary storage); MODULE-006-04 (no-autonomous-execution guard); EPIC-005 decision flows (Chunk B). |
| Isolation Level | Testable with contract conformance checks (without executing AI). |
| Parallel? | Yes |
| Risk Level | High |
| Flag for Review | Yes |
| Cross-Epic Dep? | Yes |

**Module boundaries / exclusions**
- **Owns**: schema/contract for evaluation outputs.
- **Excludes**: generating the recommendation via a specific AI/stack; defining any “hidden” extra output fields not required by PRD.

**Decomposition elements**
- Define evaluation types supported: time requests, exceptional sessions, admin-submitted cases, broader governance recommendations (per FR-101).

### MODULE-006-03: Judge Summary Storage + Linkage Contract
| Field | Value |
| --- | --- |
| Responsibility | Store a summary of each Judge evaluation and link it to the related request or case. |
| User Stories | US-006-07 |
| Included Epic Coverage | EPIC-006 |
| Related PRD IDs | FR-034 |
| Module Type | Domain Logic |
| Public Interface | Inputs: persist_summary(evaluation_id, summary_fields). Outputs: summary_id linked to request/case; retrieval contract for mother review. |
| Dependencies | MODULE-006-02; Cross-Epic: request/case IDs (Chunk B). |
| Consumed By | EPIC-005 final decisions (Chunk B) and history views (Chunk D). |
| Isolation Level | Testable with linkage fixtures. |
| Parallel? | Yes |
| Risk Level | Medium |
| Flag for Review | No |
| Cross-Epic Dep? | Yes |

**Module boundaries / exclusions**
- **Owns**: summary fields required by FR-034 (timestamp, recommendation, proposed action if any, reasoning outline) and linkage constraints.
- **Excludes**: persistence implementation (NFR-001 is addressed cross-cutting; do not choose storage).

**Decomposition elements**
- Define required summary field list exactly per FR-034.

### MODULE-006-04: No-Autonomous-Execution Guard (Mother Approval Required)
| Field | Value |
| --- | --- |
| Responsibility | Ensure Judge-proposed actions never execute without explicit mother approval, and that mother can reject/modify proposals before final decision. |
| User Stories | US-006-04 |
| Included Epic Coverage | EPIC-006 |
| Related PRD IDs | FR-100 |
| Module Type | Utility |
| Public Interface | Inputs: proposed_action; actor; approval_state. Outputs: executable? {yes/no} + reason; audit linkage contract. |
| Dependencies | MODULE-010-02 (approval gate contract); Cross-Epic: final decision recording (Chunk B). |
| Consumed By | Any flow attempting to apply a Judge-proposed action (requests/sessions/cases). |
| Isolation Level | Testable with approval-state fixtures. |
| Parallel? | Yes |
| Risk Level | High |
| Flag for Review | Yes |
| Cross-Epic Dep? | Yes |

**Module boundaries / exclusions**
- **Owns**: gating rules (“no execution before mother approval”) as a contract.
- **Excludes**: how actions are executed (owned by domain modules); UI workflow.

**Decomposition elements**
- Define preconditions for execution and required linkage to the mother approval event.

#### EPIC-006 Dependency Map (This Epic Only)
- MODULE-006-02 depends on MODULE-006-01
- MODULE-006-03 depends on MODULE-006-02
- MODULE-006-04 depends on MODULE-010-02

#### EPIC-006 Coverage Matrix
| User Story | Module IDs | Covered? |
| --- | --- | --- |
| US-006-01: Judge access to core household context | MODULE-006-01 | ✅ |
| US-006-02: Judge read-only access to seven data categories | MODULE-006-01 | ✅ |
| US-006-03: Judge recommendations and stored reasoning summary | MODULE-006-02, MODULE-006-03 | ✅ |
| US-006-04: Prevent autonomous execution of Judge proposals | MODULE-006-04, MODULE-010-02 | ✅ |
| US-006-05: Judge supports defined evaluation scope | MODULE-006-02 | ✅ |
| US-006-06: Apply configured household rules to Judge decisions | MODULE-006-01, MODULE-010-01 | ✅ |
| US-006-07: Store Judge evaluation summaries linked to requests/cases | MODULE-006-03 | ✅ |

---

## C3 — Local Dependency Notes (Within Chunk C Only)
- EPIC-010 rules registry is a **hard input** to EPIC-006 Judge evaluation per PRD/EPIC dependency.
- EPIC-006 modules integrate with request/case flows (Chunk B) and history/record types (Chunk D) but must not duplicate those modules.

## C4 — Open Questions (Chunk C Specific)
- **None for FR-101** — additional reasoning detail for the mother is modeled on `MODULE-006-02` / `MODULE-006-03` (`mother_only_reasoning_detail`). Remaining work is pipeline/UI enforcement, not undefined policy (see `MDAP.md` §6).

