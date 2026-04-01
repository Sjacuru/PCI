## MDAP Skeleton (Structure + Proposed Modules Only)

### Scope / Inputs (Read-Only)
- **Immediate decomposition source**: `Plan/02_EPIC/EPIC.md` (approved)
- **Scope ceiling + traceability**: `Plan/01_PRD/PRD.md` (clarification only; no scope expansion)
- **MDAP scope-lock**: `Plan/03_MDAP/00_MDAP_SCOPE_LOCK.md`
- **Hard constraints**: `Plan/CONTEXT.md`
- **Governance**: `Plan/UNIVERSAL_PHASE_GATES.md`, `Plan/agents.md`, `Plan/PIPELINE.md`, `Plan/development.md`, `Plan/README_PLAN.md`

### What This Skeleton Is / Is Not
- **Is**: MDAP section structure + proposed module names + purpose statements + preliminary boundaries + preliminary decomposition areas + dependency notes + recommended chunking.
- **Is not**: full action plans, implementation details, architecture decisions, or stack selections.

---

## 0 — Canonical Epic Inventory (MDAP Consumption)
From `EPIC.md` `5A.1`:
- EPIC-001: Household & User Management
- EPIC-002: Scheduling & Time Allocation
- EPIC-003: Time Balance & Debt Management
- EPIC-004: Session Governance
- EPIC-005: Child Time Requests & Case Management
- EPIC-006: The Judge System
- EPIC-007: Voice & Direct Command Interface
- EPIC-008: Observations & History
- EPIC-009: Child Views & Privacy
- EPIC-010: Rules, Decisions & Parent Authority

---

## 1 — Known Ambiguity / Missing Information (Impacts Module Boundaries)
From `EPIC.md` `5A.5`:
- **FR-019**: content-filter policy placeholder (“heavy content filtered at display time”) impacts boundaries between **observations/history** and **child view privacy**.
- **FR-101**: Judge “reasoning trail” detail level impacts boundaries of **Judge summary storage**, **decision records**, and **admin-visible detail**.

---

## 2 — Cross-Cutting Coverage Flags (Must Be Represented in Modules)
From `EPIC.md` coverage matrix `5A.2` (⚠ items):
- **NFR-001 persistence** (⚠) — ensure every record type is persistable and retrievable across sessions.
- **NFR-002 web-accessible UI** (⚠) — ensure admin + child views are represented as interface-facing modules without selecting any specific UI tech.
- **NFR-004 low-maintenance guidance** (⚠) — keep modules minimal; avoid optional complexity in first pass.

---

## 3 — Recommended Chunk Grouping for Detailed MDAP Expansion
Aligned to `00_MDAP_SCOPE_LOCK.md` (process per Epic; group for review safety):
- **Group A (Foundation + Time model)**: EPIC-001, EPIC-002, EPIC-003
- **Group B (Operational governance)**: EPIC-004, EPIC-010
- **Group C (Request/Judge workflows)**: EPIC-005, EPIC-006
- **Group D (Interaction + visibility + history)**: EPIC-007, EPIC-008, EPIC-009

Recommended generation order (hard dependency aware):
1. EPIC-001 → 2. EPIC-002 → 3. EPIC-003 → 4. EPIC-004 → 5. EPIC-010 → 6. EPIC-005 → 7. EPIC-006 → 8. EPIC-007 → 9. EPIC-008 → 10. EPIC-009

---

## 4 — Proposed Module Catalog (Skeleton)

### 4.1 — EPIC-001 Modules (Derived from: FR-001, FR-002, FR-003, FR-004)

#### MODULE-EPIC-001-01: Household Boundary & Membership
- **Purpose**: Maintain the single-household boundary and associate all records to that household.
- **Related PRD IDs**: FR-001
- **Preliminary boundaries**
  - Owns: household identity/boundary, membership association
  - Does not own: permissions logic (see EPIC-001-02), profile media display rules (see EPIC-001-03)
- **Preliminary decomposition areas (no action plans)**
  - household creation / selection (single household only)
  - record association rules (all record types attach to household)
- **Initial dependency notes**
  - Upstream: none
  - Downstream: schedules, balances, observations, requests/cases all depend on household boundary

#### MODULE-EPIC-001-02: Role Model & Permissions Surface (Mother/Father/Child)
- **Purpose**: Represent roles and expose role-based permission checks for downstream modules.
- **Related PRD IDs**: FR-002, FR-105 (authority rule impacts permissions), FR-104 (risk classification impacts approvals)
- **Preliminary boundaries**
  - Owns: role assignment model; permission predicates used by other modules
  - Does not own: approval workflows (see EPIC-010 modules), UI routing (see EPIC-009 modules)
- **Preliminary decomposition areas**
  - role assignment and enforcement points (admin vs child)
  - permission checks for “who can create/approve/see”
- **Initial dependency notes**
  - Depends on: MODULE-EPIC-001-01

#### MODULE-EPIC-001-03: Child Profile Management
- **Purpose**: Create and edit child profiles (including display attributes).
- **Related PRD IDs**: FR-003, FR-004
- **Preliminary boundaries**
  - Owns: child profile create/edit; profile picture reference
  - Does not own: schedule definition (EPIC-002), privacy filtering (EPIC-009)
- **Preliminary decomposition areas**
  - child list, create/edit flows (admin-only)
  - profile picture reference handling (storage decision deferred)
- **Initial dependency notes**
  - Depends on: MODULE-EPIC-001-02
  - Blocks: EPIC-002 schedule definition requires child profiles (EPIC hard dependency)

---

### 4.2 — EPIC-002 Modules (Derived from: FR-005, FR-006, FR-007, FR-010; plus NFR-004 guidance)

#### MODULE-EPIC-002-01: Weekly Schedule Definition
- **Purpose**: Define per-child Monday–Sunday schedule values in HH:MM.
- **Related PRD IDs**: FR-005, FR-007 (week definition), NFR-004 (⚠ low-maintenance: minimize setup friction)
- **Preliminary boundaries**
  - Owns: schedule data entry/validation constraints at the domain level (HH:MM semantics; week days)
  - Does not own: time balance calculation (EPIC-003)
- **Preliminary decomposition areas**
  - schedule model (Mon–Sun)
  - HH:MM representation rules (minutes internal, display HH:MM) (ties to context constraint)
- **Initial dependency notes**
  - Depends on: MODULE-EPIC-001-03 (child exists)

#### MODULE-EPIC-002-02: Schedule Replication / Active Pattern
- **Purpose**: Apply saved weekly schedule forward until changed.
- **Related PRD IDs**: FR-006
- **Preliminary boundaries**
  - Owns: “active schedule pattern” concept and replication semantics
  - Does not own: weekly reset debt logic (EPIC-003)
- **Preliminary decomposition areas**
  - activation rules and replacement
  - retrieval of schedule for arbitrary future dates (pattern-based)
- **Initial dependency notes**
  - Depends on: MODULE-EPIC-002-01

#### MODULE-EPIC-002-03: Day Resolution & Within-Week Carryover Rules
- **Purpose**: Resolve a date to a day-specific schedule value (Mon–Sun), and handle carryover expiration rules at week boundary.
- **Related PRD IDs**: FR-007, FR-010
- **Preliminary boundaries**
  - Owns: “what schedule applies today” resolution; carryover window boundaries (Mon–Sun)
  - Does not own: negative debt reset (EPIC-003)
- **Preliminary decomposition areas**
  - date → day-of-week resolution
  - carryover eligibility within week; end-of-Sunday expiry
- **Initial dependency notes**
  - Depends on: MODULE-EPIC-002-02
  - Blocks: EPIC-003 daily availability behavior depends on this (EPIC hard dependency)

---

### 4.3 — EPIC-003 Modules (Derived from: FR-008, FR-009, FR-011, FR-012, FR-013)

#### MODULE-EPIC-003-01: Time Balance Model (Allowed vs Consumed)
- **Purpose**: Represent and expose allowed time and consumed time per child per date, displayed as HH:MM.
- **Related PRD IDs**: FR-008
- **Preliminary boundaries**
  - Owns: balance/consumed representations and invariants (incl. display semantics)
  - Does not own: schedule definition (EPIC-002) or session governance rules (EPIC-004)
- **Preliminary decomposition areas**
  - balance calculation inputs (schedule-derived availability)
  - consumption aggregation display (HH:MM)
- **Initial dependency notes**
  - Depends on: MODULE-EPIC-002-03

#### MODULE-EPIC-003-02: Session Consumption Ledger (1:1, 10-min updates, retroactive start)
- **Purpose**: Track time consumption during sessions and log consumption events per rules.
- **Related PRD IDs**: FR-009
- **Preliminary boundaries**
  - Owns: consumption event model; update cadence requirement (every 10 minutes) as a functional behavior (not a tech scheduler decision)
  - Does not own: start/stop authorization (EPIC-004)
- **Preliminary decomposition areas**
  - retroactive start timestamp handling
  - consumption event logging semantics
- **Initial dependency notes**
  - Depends on: MODULE-EPIC-003-01

#### MODULE-EPIC-003-03: Manual Adjustments + Negative Balance + Weekly Debt Reset
- **Purpose**: Apply admin time adjustments, allow negative balances, and reset debt at week boundary.
- **Related PRD IDs**: FR-011, FR-012, FR-013
- **Preliminary boundaries**
  - Owns: adjustment record semantics (actor/reason/timestamp), negative representation, weekly reset rule
  - Does not own: approval policies for “high-impact” (EPIC-010)
- **Preliminary decomposition areas**
  - adjustment entry and audit fields
  - weekly boundary reset semantics (Mon start)
- **Initial dependency notes**
  - Depends on: MODULE-EPIC-003-01
  - Downstream: EPIC-004 session governance depends on these concepts (EPIC hard dependency)

---

### 4.4 — EPIC-004 Modules (Derived from: FR-014, FR-015, FR-045, FR-104)

#### MODULE-EPIC-004-01: Session Classification (Normal vs Exceptional)
- **Purpose**: Classify session requests deterministically using schedule, available time, and allowed hours (9 AM–9 PM).
- **Related PRD IDs**: FR-014, FR-015
- **Preliminary boundaries**
  - Owns: classification predicates and outputs (normal/exceptional)
  - Does not own: Judge evaluation (EPIC-006) or approvals (EPIC-010)
- **Preliminary decomposition areas**
  - rule checks: scheduled day; sufficient time; within allowed hours
  - exceptional routing triggers (any condition fails)
- **Initial dependency notes**
  - Depends on: EPIC-002/003 modules (schedule + balance)

#### MODULE-EPIC-004-02: Session Lifecycle Control (Start/Stop)
- **Purpose**: Start and stop sessions and coordinate with consumption ledger.
- **Related PRD IDs**: FR-014, FR-015, FR-009 (consumption coupling)
- **Preliminary boundaries**
  - Owns: session start/stop record semantics and linkage to consumption logging
  - Does not own: stop-state enforcement (EPIC-004-03)
- **Preliminary decomposition areas**
  - session identity and linkage to child/date
  - start/stop events (including retroactive start input surface; no UI decision)
- **Initial dependency notes**
  - Depends on: MODULE-EPIC-004-01, MODULE-EPIC-003-02

#### MODULE-EPIC-004-03: Administrative Stop-State Enforcement
- **Purpose**: Apply and clear a stop state that prevents new/continued sessions without device blocking.
- **Related PRD IDs**: FR-045
- **Preliminary boundaries**
  - Owns: stop state model and enforcement checks
  - Does not own: device/platform integration (explicitly out of scope)
- **Preliminary decomposition areas**
  - stop state application/clear semantics
  - enforcement points in session lifecycle
- **Initial dependency notes**
  - Depends on: MODULE-EPIC-004-02

#### MODULE-EPIC-004-04: Action Risk Classification Surface (Session-related)
- **Purpose**: Expose session-related actions as high-impact vs low-risk per canonical classification list.
- **Related PRD IDs**: FR-104
- **Preliminary boundaries**
  - Owns: classification mapping for session actions (no policy invention)
  - Does not own: approval execution (EPIC-010)
- **Preliminary decomposition areas**
  - action taxonomy for sessions; mapping to “requires mother approval”
- **Initial dependency notes**
  - Feeds: EPIC-010 approval gate modules

---

### 4.5 — EPIC-010 Modules (Derived from: FR-031, FR-032, FR-033, FR-035, FR-036, FR-046, FR-105; plus NFR-005, NFR-006, NFR-007)

#### MODULE-EPIC-010-01: Household Rules Registry (Natural Language + Severity + Reward/Penalty)
- **Purpose**: Store and retrieve household rules and their organization (severity; reward/penalty).
- **Related PRD IDs**: FR-031, FR-032, FR-033
- **Preliminary boundaries**
  - Owns: rule records and categorization
  - Does not own: Judge evaluation logic (EPIC-006) but must provide rule access
- **Preliminary decomposition areas**
  - rule entry/update semantics (no UI/tech decisions)
  - rule retrieval interfaces for Judge + audits
- **Initial dependency notes**
  - Downstream: EPIC-006 depends on rules as inputs (EPIC hard dependency)

#### MODULE-EPIC-010-02: Approval Gate + Authority Enforcement (Mother Final, Father Proxy)
- **Purpose**: Enforce mother approval requirement for high-impact actions; allow father actions subject to mother override rules.
- **Related PRD IDs**: FR-035, FR-105, FR-104 (classification inputs)
- **Preliminary boundaries**
  - Owns: approval event model; authority checks; override recording hooks
  - Does not own: UI flows for approval (EPIC-009)
- **Preliminary decomposition areas**
  - high-impact gating semantics
  - proxy actions and override record linkage
- **Initial dependency notes**
  - Depends on: MODULE-EPIC-001-02 (roles), inputs from other modules’ risk classification

#### MODULE-EPIC-010-03: Auto-Execute Low-Risk Actions Surface
- **Purpose**: Allow low-risk actions to proceed when they match pre-approved rules; ensure audit logging linkage.
- **Related PRD IDs**: FR-036
- **Preliminary boundaries**
  - Owns: low-risk action eligibility and execution gating semantics (not the action implementations)
  - Does not own: the specific domain actions (owned by their domain modules)
- **Preliminary decomposition areas**
  - low-risk routing semantics
  - audit linkage requirements (ties to history/log modules)
- **Initial dependency notes**
  - Depends on: classification definitions (FR-104) and domain action triggers

#### MODULE-EPIC-010-04: Decision Reversal Records
- **Purpose**: Record reversals linked to original decisions; preserve immutability of original records.
- **Related PRD IDs**: FR-046, NFR-005, NFR-006
- **Preliminary boundaries**
  - Owns: reversal record semantics and linkage
  - Does not own: which decisions are reversible in UI (deferred)
- **Preliminary decomposition areas**
  - reversal creation and linkage constraints
  - visibility in history as separate record type
- **Initial dependency notes**
  - Depends on: decision record module(s) (EPIC-005 / EPIC-008)

---

### 4.6 — EPIC-005 Modules (Derived from: FR-016, FR-017, FR-023, FR-118, FR-028, FR-030, FR-037)

#### MODULE-EPIC-005-01: Request Intake (Child Time Requests)
- **Purpose**: Allow child users to submit time requests and place them into an admin review queue.
- **Related PRD IDs**: FR-016
- **Preliminary boundaries**
  - Owns: request record model; submission constraints; queue semantics
  - Does not own: Judge evaluation (EPIC-006) or final decision recording (EPIC-005-03)
- **Preliminary decomposition areas**
  - request submission and status lifecycle (pending → decided)
- **Initial dependency notes**
  - Depends on: roles/identity (EPIC-001)

#### MODULE-EPIC-005-02: Case Construction & Submission (Admin + Escalation Control)
- **Purpose**: Create cases from relevant household info and submit for Judge evaluation; ensure denied requests do not auto-escalate.
- **Related PRD IDs**: FR-023, FR-118, FR-028, FR-030
- **Preliminary boundaries**
  - Owns: case record model; linkage to supporting artifacts (observations, rules, history references)
  - Does not own: Judge evaluation output generation (EPIC-006)
- **Preliminary decomposition areas**
  - case creation sources and linkage rules (references, not data duplication)
  - explicit escalation semantics
- **Initial dependency notes**
  - Depends on: EPIC-008 (record types/history) as a soft dependency; rules (EPIC-010) for Judge inputs

#### MODULE-EPIC-005-03: Final Decision Recording (Requests/Cases)
- **Purpose**: Record final outcomes (approved/denied/modified) with actor, summary, timestamp and linkage to the originating request/case.
- **Related PRD IDs**: FR-037, FR-043 (history), FR-105 (authority)
- **Preliminary boundaries**
  - Owns: final decision record semantics for request/case flows
  - Does not own: authority enforcement (EPIC-010-02), but consumes its outcomes
- **Preliminary decomposition areas**
  - decision states and linkage to Judge summary
  - override linkage (mother overrides father decision)
- **Initial dependency notes**
  - Depends on: EPIC-006 summaries, EPIC-010 approval gate

---

### 4.7 — EPIC-006 Modules (Derived from: FR-098, FR-099, FR-100, FR-101, FR-102, FR-029, FR-034)

#### MODULE-EPIC-006-01: Judge Input Assembly (Data Access Scope)
- **Purpose**: Assemble the canonical set of inputs the Judge may access (read-only) per the defined data categories.
- **Related PRD IDs**: FR-029, FR-098
- **Preliminary boundaries**
  - Owns: “what data categories are included” and retrieval contracts
  - Does not own: persistence mechanism (tech choice deferred)
- **Preliminary decomposition areas**
  - input category contract alignment (schedules, balances, observations, decisions, rules, identities, command history)
- **Initial dependency notes**
  - Depends on: modules from EPIC-002/003/008/010/007/001

#### MODULE-EPIC-006-02: Judge Evaluation Request/Response Envelope
- **Purpose**: Represent a Judge evaluation request and resulting recommendation/proposed action output.
- **Related PRD IDs**: FR-099, FR-101
- **Preliminary boundaries**
  - Owns: evaluation request model; output model (recommendation vs proposed exact action)
  - Does not own: approval execution (FR-100 → EPIC-010)
- **Preliminary decomposition areas**
  - evaluation types coverage: time requests, exceptional sessions, admin cases, broader behavior/privileges
- **Initial dependency notes**
  - Depends on: MODULE-EPIC-006-01, rules registry (EPIC-010-01)

#### MODULE-EPIC-006-03: Judge Summary Storage & Retrieval
- **Purpose**: Store and retrieve Judge evaluation summaries linked to requests/cases/sessions.
- **Related PRD IDs**: FR-034, NFR-001 (⚠ persistence), NFR-005 (trusted history)
- **Preliminary boundaries**
  - Owns: summary record semantics and linkage
  - Does not own: “reasoning trail detail level” beyond summary (blocked by FR-101 clarification)
- **Preliminary decomposition areas**
  - summary fields required by FR-034
  - linkage constraints to downstream final decisions
- **Ambiguity flag**
  - **Blocked/unclear** until FR-101 “reasoning trail” level is defined.
- **Initial dependency notes**
  - Depends on: MODULE-EPIC-006-02; consumed by EPIC-005 decisions and EPIC-008 history

#### MODULE-EPIC-006-04: No-Autonomous-Execution Guard
- **Purpose**: Enforce that Judge-proposed actions do not execute without explicit mother approval.
- **Related PRD IDs**: FR-100
- **Preliminary boundaries**
  - Owns: guard semantics and audit linkage
  - Does not own: approval event creation (EPIC-010-02)
- **Preliminary decomposition areas**
  - “proposed action” gating semantics
- **Initial dependency notes**
  - Depends on: EPIC-010 approval gate

---

### 4.8 — EPIC-007 Modules (Derived from: FR-024, FR-025, FR-026, FR-027, FR-103)

#### MODULE-EPIC-007-01: Command Intake (Voice + Direct)
- **Purpose**: Accept commands via voice input and direct entry, capturing the raw command and actor.
- **Related PRD IDs**: FR-024, FR-025, FR-041 (logging), FR-103 (supported types)
- **Preliminary boundaries**
  - Owns: command submission envelope and linkage to actor
  - Does not own: interpretation policy (EPIC-007-02)
- **Preliminary decomposition areas**
  - input capture and normalization boundaries (no transcription tech assumed)
- **Initial dependency notes**
  - Depends on: EPIC-001 roles

#### MODULE-EPIC-007-02: Command Interpretation + Supported-Type Mapping
- **Purpose**: Map submitted commands to the six supported command types and route to the correct domain workflow.
- **Related PRD IDs**: FR-103, FR-027
- **Preliminary boundaries**
  - Owns: supported-type mapping contract; routing outputs
  - Does not own: domain actions (owned by EPIC-003/004/005/008/etc.)
- **Preliminary decomposition areas**
  - supported type mapping outputs (Time Adjustment, Observation Log, Judge Request, Request Decision, Session Control, Information Query)
  - confidence/ambiguity handling boundary (see EPIC-007-03)
- **Initial dependency notes**
  - Depends on: domain modules for routable actions

#### MODULE-EPIC-007-03: Clarification Flow for Ambiguous/Unsupported Commands
- **Purpose**: Prevent execution of ambiguous/unsupported commands; request clarification options.
- **Related PRD IDs**: FR-026
- **Preliminary boundaries**
  - Owns: clarification request record semantics
  - Does not own: UI specifics for showing options (EPIC-009)
- **Preliminary decomposition areas**
  - ambiguity detection triggers and response contract (options list)
- **Initial dependency notes**
  - Depends on: MODULE-EPIC-007-02

---

### 4.9 — EPIC-008 Modules (Derived from: FR-018, FR-019, FR-020, FR-021, FR-022, FR-041, FR-042, FR-043, FR-044; plus NFR-001)

#### MODULE-EPIC-008-01: Record Type Taxonomy (Observation / Case / Judge Summary / Final Decision)
- **Purpose**: Enforce distinct record types and their identity in history.
- **Related PRD IDs**: FR-022
- **Preliminary boundaries**
  - Owns: record type enumeration and shared identity/linkage rules
  - Does not own: each record’s specific fields (owned by their modules)
- **Preliminary decomposition areas**
  - cross-record linking rules for traceability
- **Initial dependency notes**
  - Consumed broadly by history view modules

#### MODULE-EPIC-008-02: Observation Logging (Admin + Child; Positive/Negative; Free Text)
- **Purpose**: Create observations (admin about child; child about self/peer) with free-text and sentiment classification.
- **Related PRD IDs**: FR-018, FR-019, FR-020, FR-021
- **Preliminary boundaries**
  - Owns: observation record semantics; actor/subject relationships; positive/negative flag
  - Does not own: content-filter policy definition (blocked by FR-019 clarification)
- **Preliminary decomposition areas**
  - admin observation creation
  - child self/peer observation creation
- **Ambiguity flag**
  - **Blocked/unclear** until FR-019 content-filter policy is defined (display-time behavior).
- **Initial dependency notes**
  - Depends on: EPIC-001 identity; feeds EPIC-009 child views and EPIC-008 history

#### MODULE-EPIC-008-03: Command History Logging
- **Purpose**: Log all submitted commands (voice/direct) with actor, timestamp, interpreted intent, and outcome.
- **Related PRD IDs**: FR-041
- **Preliminary boundaries**
  - Owns: command-history record semantics
  - Does not own: command intake (EPIC-007)
- **Preliminary decomposition areas**
  - log schema constraints and linkage to routed domain outcomes
- **Initial dependency notes**
  - Depends on: EPIC-007 output; provides Judge input category (FR-029)

#### MODULE-EPIC-008-04: Time Change Logging + Decision Logging + Admin History View
- **Purpose**: Persist and display history for time changes, final decisions, Judge summaries, and observations to authorized admins.
- **Related PRD IDs**: FR-042, FR-043, FR-044, NFR-001 (⚠ persistence), NFR-005 (trusted history)
- **Preliminary boundaries**
  - Owns: history query model and admin visibility surface (no UI tech assumed)
  - Does not own: privacy filtering rules for child views (EPIC-009)
- **Preliminary decomposition areas**
  - history retrieval filters by role
  - ordering and linkage across record types
- **Initial dependency notes**
  - Depends on: records created by EPIC-003/005/006/008 modules

---

### 4.10 — EPIC-009 Modules (Derived from: FR-038, FR-039, FR-040; plus NFR-002)

#### MODULE-EPIC-009-01: Child View Data Contract (Time/Schedule/Requests/Decision Summaries)
- **Purpose**: Define what data a child can access in their own view and how it is presented at the domain-contract level (no UI tech).
- **Related PRD IDs**: FR-038, NFR-002 (⚠ web UI), NFR-003 (child-understandable)
- **Preliminary boundaries**
  - Owns: child-view accessible dataset contract
  - Does not own: admin history view (EPIC-008)
- **Preliminary decomposition areas**
  - child time status view contract
  - request status and final summary view contract
- **Initial dependency notes**
  - Depends on: EPIC-002/003/005/006 data

#### MODULE-EPIC-009-02: Privacy Filtering (Hide Raw Admin Observations)
- **Purpose**: Prevent children from seeing raw admin observations by default.
- **Related PRD IDs**: FR-039
- **Preliminary boundaries**
  - Owns: privacy filter predicates applied to child-visible history
  - Does not own: configurable visibility controls (FR-040 deferred / optional)
- **Preliminary decomposition areas**
  - role-based filtering rules
  - interaction with content filtering (FR-019) (boundary ambiguity)
- **Ambiguity flag**
  - Boundary with FR-019 “content filtering at display time” is unclear until policy is defined.
- **Initial dependency notes**
  - Depends on: EPIC-008 records, EPIC-001 roles

#### MODULE-EPIC-009-03: Optional Visibility Configuration Surface (Deferred/COULD)
- **Purpose**: Represent configurable visibility settings if included (COULD; deferred from v1 per PRD).
- **Related PRD IDs**: FR-040 (COULD)
- **Preliminary boundaries**
  - Owns: configuration model only (do not expand scope)
- **Preliminary decomposition areas**
  - setting definitions (what can be toggled)
- **Initial dependency notes**
  - Must not block v1 module completeness; treat as deferred unless explicitly pulled in later.

---

## 5 — Preliminary Cross-Epic Dependency Notes (Carry Forward)
From `EPIC.md` `5A.4`:
- Hard: EPIC-001 → EPIC-002 → EPIC-003 → EPIC-004
- Hard: EPIC-010 → EPIC-006; EPIC-005 → EPIC-006
- Soft: EPIC-008 ⟹ EPIC-005; EPIC-008 ⟹ EPIC-009

---

## 6 — Next-Step Guidance (For Detailed MDAP Runs)
When expanding this skeleton into per-Epic MDAP outputs (per `MDAP_PROMPT.md`):
- Keep each Epic’s modules **strictly within that Epic’s user stories/outcomes** (no cross-epic story capture).
- For each Epic expansion, add:
  - within-epic dependency map (no cycles)
  - within-epic coverage matrix (every user story mapped)
  - context update block for module registry (append-only registry behavior; do not modify existing `Plan/CONTEXT.md` content)

