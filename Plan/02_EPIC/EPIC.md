## EPIC DOCUMENT — EPIC Decomposition Output (PRD v1.1)

## OUTPUT SPECIFICATION
Files to create/update:
- Create: `/docs/epics/EPIC-DOCUMENT-v1.md` (or `EPIC-001.md` through `EPIC-010.md`)
- Update: `/docs/CONTEXT.md` (replace Section 4B)
- Create: `/docs/5A-PHASE-TRANSITION-NOTE.md`

---

## EPIC HEADER

## Epic Title
PRD v1.1 → EPIC Decomposition (EPIC-001 through EPIC-010)

---

## Epic Goal
Decompose PRD v1.1 Section 4A in-scope requirements into outcome-focused Epics with traceable User Stories and measurable acceptance criteria, without adding new scope.

---

## Scope Statement

**In Scope (canonical IDs from PRD Section 4A):**
- FR-001 through FR-046
- FR-098 through FR-105
- FR-118
- NFR-001 through NFR-007

**Out of Scope (Scope Ceiling Boundary):**
“This PRD covers household-level tracking, rule-based session governance, observation recording, request handling, Judge-assisted recommendations, and visible decision history, and only those areas. Any requirement not traceable to a stated user need or business goal in this document is out of scope by default.”

**[ASSUMPTION] & [THRESHOLD NEEDED] Items:**
None carried forward from PRD.

---

## Why This Matters
This header establishes the canonical scope boundary and prevents scope creep: PRD Section 4A provides the authoritative in-scope ID list and constraints; the full PRD is used only to elaborate those in-scope items.

---

# EPICS & USER STORIES

## EPIC-001: Household & User Management
**Derived from:** FR-001, FR-002, FR-003, FR-004

**Strategic Goal:**
Provide a single-household boundary and role-based user model so household administrators can manage child profiles within the system.

**Epic Definition of Done:**
- [ ] Household boundary exists and all records are associated to the single household (FR-001)
- [ ] Roles mother/father/child exist and permission behavior follows PRD constraints (FR-002)
- [ ] Admins can create/edit child profiles (FR-003)
- [ ] Profile picture support is available (FR-004)
- [ ] No story introduces technology choices or implementation methods

## Risk / Assumption Field
None identified.

## User Stories

### US-001-01: Single household boundary
As a mother, I want the system to store all users and records within a single household boundary, so that the household is the sole organizational scope.
- Acceptance Criteria:
  - [ ] Creating a second household boundary is not supported; all created records belong to the one household (FR-001).
  - [ ] For any record type in scope (users, schedules, observations, requests, decisions), the system associates it with the household (FR-001).
- References: FR-001

### US-001-02: Role assignment and role-based behavior
As a mother, I want to assign each user the role mother, father, or child, so that the system can enforce role-based behaviors described in the PRD.
- Acceptance Criteria:
  - [ ] A user can be assigned exactly one role from {mother, father, child} (FR-002).
  - [ ] Child users cannot access administrative-only views/actions defined for mother/father (FR-002).
- References: FR-002

### US-001-03: Create and edit child profiles
As a father, I want to create and edit child profiles, so that the household can keep child information current for scheduling and history.
- Acceptance Criteria:
  - [ ] An admin can create a child profile and later edit its display fields and save changes (FR-003).
  - [ ] The updated child profile information is visible in the child list after save (FR-003).
- References: FR-003

### US-001-04: Optional profile picture
As a child user, I want my profile to optionally show a picture, so that I can recognize my profile quickly in the interface.
- Acceptance Criteria:
  - [ ] A profile can store one picture reference (FR-004).
  - [ ] The picture is displayed in the profile view and child listing when present (FR-004).
- References: FR-004

## Dependencies (Epic-Level)
- Hard Blocking Dependencies: None identified.
- Soft Dependencies: None identified.
- External Dependencies (out of scope): None identified.

---

## EPIC-002: Scheduling & Time Allocation
**Derived from:** FR-005, FR-006, FR-007, FR-010

**Strategic Goal:**
Allow administrators to define and apply a weekly schedule that determines daily time availability with Monday–Sunday week boundaries and within-week carryover.

**Epic Definition of Done:**
- [ ] Admin can set per-child daily time for Mon–Sun in HH:MM (FR-005)
- [ ] Weekly schedule can be replicated forward until changed (FR-006)
- [ ] Day-based schedule application resolves any date to day-of-week value (FR-007)
- [ ] Unused daily time carryover within week; expires at end of Sunday (FR-010)
- [ ] No story introduces technology choices or implementation methods

## Risk / Assumption Field
None identified.

## User Stories

### US-002-01: Define weekly schedule per child
As a mother, I want to define available time per child for each day of the week in HH:MM format, so that each child has a clear weekly schedule.
- Acceptance Criteria:
  - [ ] An admin can set a Monday–Sunday schedule for a selected child and save it (FR-005).
  - [ ] Saved values are displayed consistently as HH:MM for all users (FR-005).
- References: FR-005

### US-002-02: Replicate schedule forward
As a father, I want to replicate a saved weekly schedule forward until changed, so that I do not need to re-enter the schedule every week.
- Acceptance Criteria:
  - [ ] An admin can apply a saved weekly schedule as the ongoing active pattern beyond the current week (FR-006).
  - [ ] The schedule remains active for future matching days until replaced (FR-006).
- References: FR-006

### US-002-03: Resolve dates using day-based schedule and Mon–Sun week
As a mother, I want the system to resolve a selected date to its day-specific schedule value using a Monday–Sunday week definition, so that daily availability is consistent and predictable.
- Acceptance Criteria:
  - [ ] For any selected date, the system uses the active day-of-week configuration to determine that date’s available time (FR-007).
  - [ ] Week boundary is treated as Monday–Sunday for scheduling resolution (FR-007).
- References: FR-007

### US-002-04: Carryover within week only
As a child user, I want unused daily time to carry forward to the next day within the same week but not into the next week, so that I can understand how unused time behaves.
- Acceptance Criteria:
  - [ ] Unused daily time is added to the next day’s available balance within the same Monday–Sunday week (FR-010).
  - [ ] Unused time remaining at end of Sunday does not carry into Monday (FR-010).
- References: FR-010

## Dependencies (Epic-Level)
- Hard Blocking Dependencies: EPIC-001 → EPIC-002 (child profiles exist before schedules can be defined).
- Soft Dependencies: None identified.
- External Dependencies (out of scope): None identified.

---

## EPIC-003: Time Balance & Debt Management
**Derived from:** FR-008, FR-009, FR-011, FR-012, FR-013

**Strategic Goal:**
Track allowed vs. consumed time, deduct time during sessions, support manual adjustments, and represent negative balances as weekly-reset debt.

**Epic Definition of Done:**
- [ ] Track allowed and consumed time per child (FR-008)
- [ ] Session consumption is 1:1, supports retroactive start, updates every 10 minutes (FR-009)
- [ ] Admin can adjust time balance with reason (FR-011)
- [ ] Balance can be negative and displayed as negative HH:MM (FR-012)
- [ ] Debt resets weekly; carryover rules follow Monday–Sunday boundary (FR-013)
- [ ] No story introduces technology choices or implementation methods

## Risk / Assumption Field
None identified.

## User Stories

### US-003-01: View allowed and consumed time
As a child user, I want to see my available time and consumed time in HH:MM for a selected date, so that I can understand my current status.
- Acceptance Criteria:
  - [ ] The system displays available time and consumed time for a selected child/date (FR-008).
  - [ ] Both values are expressed in HH:MM format (FR-008).
- References: FR-008

### US-003-02: Deduct time during active sessions with 10-minute updates
As a mother, I want the system to deduct time in real time during an approved session and update the balance every 10 minutes, so that time use is recorded consistently.
- Acceptance Criteria:
  - [ ] During an active session, 1 minute elapsed consumes 1 minute of time (FR-009).
  - [ ] During an active session, remaining balance updates at 10-minute intervals and a consumption event is logged (FR-009).
- References: FR-009

### US-003-03: Retroactive session start logging
As a father, I want to log a session start retroactively by providing a past timestamp, so that the system can calculate elapsed time accurately when start is reported late.
- Acceptance Criteria:
  - [ ] An admin can record a session start time in the past and the system deducts elapsed time from that timestamp (FR-009).
  - [ ] The resulting consumed-time change is reflected in the child’s displayed balance (FR-009).
- References: FR-009

### US-003-04: Manual time adjustment with reason
As a mother, I want to apply a positive or negative manual time adjustment with a reason, so that discretionary decisions are recorded with actor, reason, and timestamp.
- Acceptance Criteria:
  - [ ] An admin can submit a positive or negative adjustment amount in HH:MM and the balance updates (FR-011).
  - [ ] The adjustment is recorded with timestamp, actor, and reason (FR-011).
- References: FR-011

### US-003-05: Negative balances visible as debt
As a mother, I want the system to allow time balances to go negative and display them as negative HH:MM, so that time debt is visible.
- Acceptance Criteria:
  - [ ] If consumption or adjustment exceeds available balance, the stored balance becomes negative (FR-012).
  - [ ] Negative balances are displayed as a negative HH:MM value (FR-012).
- References: FR-012

### US-003-06: Weekly debt reconciliation at week boundary
As a child user, I want weekly debt to reset at the start of a new Monday–Sunday week, so that I understand that prior-week debt does not reduce the next week’s schedule.
- Acceptance Criteria:
  - [ ] A negative balance at end of Sunday is reset/erased on Monday such that the new week begins with the full scheduled balance (FR-013).
  - [ ] Within-week carryover rules do not apply across week boundary (FR-013).
- References: FR-013

## Dependencies (Epic-Level)
- Hard Blocking Dependencies: EPIC-002 → EPIC-003 (day-based schedule resolution required for daily availability).
- Soft Dependencies: None identified.
- External Dependencies (out of scope): None identified.

---

## EPIC-004: Session Governance
**Derived from:** FR-014, FR-015, FR-045, FR-104

**Strategic Goal:**
Start and stop sessions using deterministic rules that classify normal vs. exceptional requests and enforce a system stop state without device blocking.

**Epic Definition of Done:**
- [ ] Normal sessions auto-approve when schedule/time/hours conditions are met (FR-014)
- [ ] Exceptional sessions route to Judge and require mother approval before starting (FR-015)
- [ ] Stop state prevents continuation/new sessions without direct device blocking (FR-045)
- [ ] High-impact vs. low-risk action classification is applied for session-related actions (FR-104)
- [ ] No story introduces technology choices or implementation methods

## Risk / Assumption Field
None identified.

## User Stories

### US-004-01: Auto-approve normal session starts
As a child user, I want a normal session start to be automatically approved when it meets the schedule, available time, and 9:00 AM–9:00 PM rules, so that I can begin approved play without extra steps.
- Acceptance Criteria:
  - [ ] A session request is auto-approved only when (a) scheduled day, (b) sufficient available time, and (c) start time within 9:00 AM–9:00 PM (FR-014).
  - [ ] The system records the auto-approval with timestamp (FR-014).
- References: FR-014

### US-004-02: Route exceptional sessions to Judge and hold for mother approval
As a mother, I want exceptional session requests (non-scheduled day, insufficient time, or outside 9:00 AM–9:00 PM) to be routed for Judge evaluation and held until mother approval, so that exceptions are governed consistently.
- Acceptance Criteria:
  - [ ] Any session request that violates at least one of the exceptional conditions is flagged exceptional and routed to the Judge (FR-015).
  - [ ] An exceptional session does not start until a mother approval event is recorded (FR-015).
- References: FR-015

### US-004-03: Administrative stop state enforcement
As a mother, I want to apply an administrative stop state to a child, so that active sessions are stopped and new sessions cannot start until the stop is cleared.
- Acceptance Criteria:
  - [ ] When stop state is applied, the system marks any active session as stopped (FR-045).
  - [ ] While stop state is active, the system prevents starting a new session for that child until cleared by an administrator (FR-045).
- References: FR-045

### US-004-04: Classify actions as high-impact vs low-risk
As a mother, I want the system to classify actions as high-impact or low-risk according to the PRD definitions, so that actions requiring mother approval are gated appropriately.
- Acceptance Criteria:
  - [ ] The system classifies time adjustments and Judge-proposed actions as high-impact and requires mother approval before execution (FR-104).
  - [ ] The system classifies automatic session time consumption as low-risk and permits it to proceed without explicit mother approval step (FR-104).
- References: FR-104

## Dependencies (Epic-Level)
- Hard Blocking Dependencies: EPIC-003 → EPIC-004 (session governance depends on availability/balance concepts).
- Soft Dependencies: None identified.
- External Dependencies (out of scope): None identified.

---

## EPIC-005: Child Time Requests & Case Management
**Derived from:** FR-016, FR-017, FR-023, FR-028, FR-030, FR-037, FR-118

**Strategic Goal:**
Allow child time requests, route them through Judge evaluation, support admin-created cases, and record final decisions with traceability and manual escalation controls.

**Epic Definition of Done:**
- [ ] Child can submit time requests (FR-016)
- [ ] Requests generate Judge evaluation before final mother decision (FR-017)
- [ ] Admin can create and submit cases for Judge evaluation (FR-023)
- [ ] Cases support broader situations beyond time adjustments (FR-028)
- [ ] Judge evaluations can recommend and propose exact actions (FR-030)
- [ ] Final decisions are recorded with required fields and linkage (FR-037)
- [ ] Denied request does not auto-escalate unless admin explicitly escalates (FR-118)
- [ ] No story introduces technology choices or implementation methods

## Risk / Assumption Field
None identified.

## User Stories

### US-005-01: Submit a child time request
As a child user, I want to submit a request for additional time tied to my profile, so that I can ask for more time through the system.
- Acceptance Criteria:
  - [ ] A child can submit a request associated with their own profile (FR-016).
  - [ ] The request appears in an admin review queue with timestamp, child identity, and requested time amount in HH:MM (FR-016).
- References: FR-016

### US-005-02: Judge evaluation before mother decision
As a mother, I want each submitted child time request to generate a Judge evaluation before I record a final decision, so that decisions consider configured rules and history.
- Acceptance Criteria:
  - [ ] A submitted time request generates a Judge evaluation entry with timestamp and reasoning (FR-017).
  - [ ] A final approve/reject/modify decision is recorded after the Judge evaluation exists (FR-017).
- References: FR-017

### US-005-03: Admin submits a case to the Judge
As a father, I want to create a case from household information and submit it to the Judge, so that the Judge can evaluate broader situations beyond a single time request.
- Acceptance Criteria:
  - [ ] An admin can create a case that references relevant household information and submit it for Judge evaluation (FR-023).
  - [ ] The case supports situations beyond time adjustments, such as rule interpretation or conflict resolution (FR-023).
- References: FR-023

### US-005-04: Judge supports broader governance recommendations
As a mother, I want the Judge to support recommendations on broader family governance situations (not only time), so that behavior and privilege questions can be evaluated consistently.
- Acceptance Criteria:
  - [ ] A case evaluation can result in recommendations not limited to adding/removing time (FR-028).
  - [ ] The evaluation output is stored with timestamp and is reviewable by the mother (FR-028).
- References: FR-028

### US-005-05: Judge may propose exact actions
As a mother, I want Judge evaluations to optionally propose exact actions (when applicable), so that I can review a concrete proposed action before approving.
- Acceptance Criteria:
  - [ ] A Judge evaluation may contain a recommendation only or a recommendation plus a proposed exact action with parameters (FR-030).
  - [ ] Proposed exact actions do not execute until mother approval is recorded (execution gating is defined by FR-100) (FR-030).
- References: FR-030

### US-005-06: Record final decisions for requests and cases
As a mother, I want the system to record a final decision state for each request or case, so that outcomes are reviewable with traceability.
- Acceptance Criteria:
  - [ ] Final decision records include state (approved/denied/modified), final actor identity, decision summary, and timestamp (FR-037).
  - [ ] The decision record is linked to the originating request or case (FR-037).
- References: FR-037

### US-005-07: Manual escalation only for denied requests
As a mother, I want a denied time request to remain a denial unless an admin explicitly escalates it, so that escalation is controlled and not automatic.
- Acceptance Criteria:
  - [ ] Denying a time request records a final denial without automatically creating a case (FR-118).
  - [ ] Escalation to a case occurs only when an admin initiates it, and the created case is linked to the original request (FR-118).
- References: FR-118

## Dependencies (Epic-Level)
- Hard Blocking Dependencies: EPIC-005 → EPIC-006 (request/case flows require Judge evaluation capability).
- Soft Dependencies: EPIC-008 ⟹ EPIC-005 (history/record types support auditability).
- External Dependencies (out of scope): None identified.

---

## EPIC-006: The Judge System
**Derived from:** FR-098, FR-099, FR-100, FR-101, FR-102, FR-029, FR-034

**Strategic Goal:**
Provide an AI-based Judge evaluation capability with defined data access, recommendation output, and explicit non-autonomous execution requiring mother approval.

**Epic Definition of Done:**
- [ ] Judge exists as AI-based system with access to required household data categories (FR-098, FR-029)
- [ ] Judge produces recommendations and may propose exact actions with stored reasoning summary (FR-099, FR-034)
- [ ] Judge has no autonomous execution authority; mother approval required before actions apply (FR-100)
- [ ] Judge applies household rules as input before rendering decisions (FR-102)
- [ ] Judge supports evaluation scope including time requests, exceptional sessions, and broader cases (FR-101)
- [ ] No story introduces technology choices or implementation methods

## Risk / Assumption Field
Missing Information flagged in PRD: “CLARIFICATION NEEDED FOR EPIC-006: FR-101: What level of detail should ‘reasoning trail’ expose to mother? (Full AI decision logic, summary explanation, or hybrid?)”

## User Stories

### US-006-01: Judge access to core household context
As a mother, I want the Judge to be an AI-based system with access to household rules, prior decisions, observations, time history, and child profiles, so that evaluations consider household context.
- Acceptance Criteria:
  - [ ] The Judge can access the data categories required for evaluation as defined in the PRD (FR-098).
  - [ ] The Judge can reference those categories when producing an evaluation summary for a request/case (FR-098).
- References: FR-098

### US-006-02: Judge read-only access to seven data categories
As a mother, I want the Judge to have read-only access to schedules, time balances, observations, prior decisions, family rules, user identities, and command history, so that evaluations are based on complete in-scope records.
- Acceptance Criteria:
  - [ ] Judge evaluation can reference each of the seven data categories listed in the PRD (FR-029).
  - [ ] Judge access to these categories is read-only for evaluation purposes (FR-029).
- References: FR-029

### US-006-03: Judge recommendations and stored reasoning summary
As a mother, I want the Judge to produce recommendations and optionally propose exact actions with a stored reasoning summary, so that I can review the basis of recommendations over time.
- Acceptance Criteria:
  - [ ] Judge evaluation output includes a recommendation and may include a proposed exact action (FR-099).
  - [ ] Each Judge evaluation is stored with timestamp and a reasoning summary (FR-099).
- References: FR-099

### US-006-04: Prevent autonomous execution of Judge proposals
As a mother, I want the system to prevent any Judge-proposed action from executing until I approve it, so that mother retains final authority over high-impact actions.
- Acceptance Criteria:
  - [ ] A Judge-proposed action does not execute until an explicit mother approval event is recorded (FR-100).
  - [ ] The mother can reject or modify the Judge’s proposal before recording a final decision (FR-100).
- References: FR-100

### US-006-05: Judge supports defined evaluation scope
As a mother, I want the Judge to support evaluations for time requests, exceptional sessions, and broader household cases (behavior, privileges, patterns), so that Judge use is not limited to time adjustments.
- Acceptance Criteria:
  - [ ] The system supports invoking the Judge for child time requests, exceptional sessions, and admin-submitted cases as described in the PRD (FR-101).
  - [ ] Judge evaluations may include recommendations beyond time adjustments, consistent with PRD scope (FR-101).
- References: FR-101

### US-006-06: Apply configured household rules to Judge decisions
As a mother, I want the Judge to apply the configured household rules as input before rendering decisions, so that recommendations are consistent with household policy.
- Acceptance Criteria:
  - [ ] The Judge receives the current household rules as input data for evaluations (FR-102).
  - [ ] When rules change, subsequent Judge evaluations use the updated rule set (FR-102).
- References: FR-102

### US-006-07: Store Judge evaluation summaries linked to requests/cases
As a mother, I want the system to store a summary of each Judge evaluation linked to the related request or case, so that I can review what the Judge recommended and why.
- Acceptance Criteria:
  - [ ] Each Judge evaluation stores a summary with timestamp, recommendation, proposed action (if any), and reasoning outline (FR-034).
  - [ ] The stored summary is linked to the related request or case (FR-034).
- References: FR-034

## Dependencies (Epic-Level)
- Hard Blocking Dependencies: EPIC-010 → EPIC-006 (Judge requires household rules as input for decisions).
- Soft Dependencies: None identified.
- External Dependencies (out of scope): None identified.

---

## EPIC-007: Voice & Direct Command Interface
**Derived from:** FR-024, FR-025, FR-026, FR-027, FR-103

**Strategic Goal:**
Provide mother-only voice commands and equivalent direct command entry with intent confirmation, ambiguity handling, and support for the six command types defined in the PRD.

**Epic Definition of Done:**
- [ ] Mother voice input can be interpreted into supported actions or information requests (FR-024)
- [ ] Supported commands can be entered directly without voice (FR-025)
- [ ] Unsupported/ambiguous voice commands do not execute and trigger clarification (FR-026)
- [ ] System confirms interpreted intent before/during execution flow per PRD (FR-027)
- [ ] Six supported command types exist (Types 1–6) (FR-103)
- [ ] No story introduces technology choices or implementation methods

## Risk / Assumption Field
None identified.

## User Stories

### US-007-01: Voice command interpretation to supported actions/queries
As a mother, I want to submit voice commands that are transcribed and interpreted into supported actions or information requests, so that I can operate the system hands-free.
- Acceptance Criteria:
  - [ ] The system provides a voice input interface, transcribes audio, and processes the transcription to match supported actions/queries (FR-024).
  - [ ] The system routes the command to the appropriate supported handler when matched (FR-024).
- References: FR-024

### US-007-02: Direct command entry without voice
As a mother, I want to enter supported commands directly without voice, so that I can perform the same actions via the UI.
- Acceptance Criteria:
  - [ ] Supported commands can be submitted as direct system input (text or form) (FR-025).
  - [ ] Direct input follows the same business rules as the corresponding voice command action (FR-025).
- References: FR-025

### US-007-03: Clarify unsupported or ambiguous voice commands
As a mother, I want unsupported or ambiguous voice commands to trigger a clarification instead of executing, so that no unintended state changes occur.
- Acceptance Criteria:
  - [ ] When a voice command cannot be mapped to a supported action or is ambiguous, no state-changing action is recorded (FR-026).
  - [ ] The system returns a clarification request with options for the mother to choose from (FR-026).
- References: FR-026

### US-007-04: Confirm interpreted intent for high-impact actions
As a mother, I want the system to confirm what it understood from my command before finalizing high-impact actions, so that I can prevent incorrect execution.
- Acceptance Criteria:
  - [ ] The system returns an interpretation response describing what was understood prior to finalizing any high-impact action (FR-027).
  - [ ] For low-risk commands, the system may proceed but still logs the interpretation (FR-027).
- References: FR-027

### US-007-05: Support six PRD-defined command types
As a mother, I want the system to support the six PRD-defined command types (time adjustment, observation log, Judge request, request decision, session control, information query), so that voice and direct input cover the expected command model.
- Acceptance Criteria:
  - [ ] All six command types can be invoked via voice or direct input (FR-103).
  - [ ] Ambiguous commands return clarification options rather than executing (FR-103).
- References: FR-103

## Dependencies (Epic-Level)
- Hard Blocking Dependencies: None identified.
- Soft Dependencies: None identified.
- External Dependencies (out of scope): None identified.

---

## EPIC-008: Observations & History
**Derived from:** FR-018, FR-019, FR-020, FR-021, FR-022, FR-041, FR-042, FR-043, FR-044

**Strategic Goal:**
Record observations and a durable history of commands, time changes, Judge summaries, and final decisions, with clear record types and admin visibility.

**Epic Definition of Done:**
- [ ] Admin observations supported (FR-018)
- [ ] Child self + peer observations supported; heavy content filtered at display time per PRD placeholder policy (FR-019)
- [ ] Observations are free text and can be positive/negative (FR-020, FR-021)
- [ ] Observations/cases/Judge summaries/final decisions are distinct record types (FR-022)
- [ ] Commands, time changes, and final decisions are logged (FR-041, FR-042, FR-043)
- [ ] Admin can view full child history across record types (FR-044)
- [ ] No story introduces technology choices or implementation methods

## Risk / Assumption Field
Placeholder in PRD: FR-019 includes “[PLACEHOLDER: content-filter policy to be defined in implementation]”.

## User Stories

### US-008-01: Admin creates observations linked to a child
As a father, I want to create an observation linked to a specific child with actor identity, date, and time, so that relevant events are recorded as part of household history.
- Acceptance Criteria:
  - [ ] An admin can create an observation linked to one child and save it (FR-018).
  - [ ] The observation includes text content, actor identity, date, and time (FR-018).
- References: FR-018

### US-008-02: Child creates self/peer observations
As a child user, I want to create observations about myself or a peer sibling, so that I can contribute my perspective to the household record.
- Acceptance Criteria:
  - [ ] A child can save an observation about themselves or another child in the household (FR-019).
  - [ ] Child observations appear immediately in system history; heavy content may be filtered at display time per the PRD placeholder policy (FR-019).
- References: FR-019

### US-008-03: Observations stored as free text
As an administrative user, I want observations to be stored as free-text entries, so that recording does not require predefined categories.
- Acceptance Criteria:
  - [ ] Observation entries accept arbitrary text input (FR-020).
  - [ ] Saved observation text is persisted and retrievable in history (FR-020).
- References: FR-020

### US-008-04: Positive and negative observation support
As an administrative user, I want observations to support both positive and negative classification, so that history reflects different types of behavior records.
- Acceptance Criteria:
  - [ ] An observation can be stored with a positive or negative classification (FR-021).
  - [ ] Both positive and negative observations appear in child history views for admins (FR-021).
- References: FR-021

### US-008-05: Distinct record types for governance history
As a mother, I want the system to store observations, cases, Judge summaries, and final decisions as separate record types, so that history is unambiguous.
- Acceptance Criteria:
  - [ ] The system persists each record type distinctly (observations, cases, Judge summaries, final decisions) (FR-022).
  - [ ] Each record identifies its type when viewed in history (FR-022).
- References: FR-022

### US-008-06: Log all submitted commands
As a mother, I want every submitted command (voice or direct) to be logged with actor, timestamp, interpreted intent, and outcome, so that command activity is reviewable.
- Acceptance Criteria:
  - [ ] Each submitted command generates a history entry containing actor, input mode, timestamp, interpreted intent, and resulting outcome state (FR-041).
  - [ ] Commands submitted via voice and direct input are both logged (FR-041).
- References: FR-041

### US-008-07: Log all time changes
As a mother, I want all time changes to be logged with actor, reason, and timestamp, so that time-affecting decisions are fully traceable.
- Acceptance Criteria:
  - [ ] Each time adjustment record includes affected child, changed amount (HH:MM), actor identity, reason, date, and time (FR-042).
  - [ ] Automatic session consumption logs are distinguishable from manual adjustments (FR-042).
- References: FR-042

### US-008-08: Log final decisions and link to origin
As a mother, I want all final decisions to be logged with summary, actor, and timestamp and linked to their requests/cases, so that outcomes are traceable and reviewable.
- Acceptance Criteria:
  - [ ] Each final decision record includes decision summary, final actor identity, date, and time (FR-043).
  - [ ] Decision records are cross-referenced to their related request or case (FR-043).
- References: FR-043

### US-008-09: Admin-visible child history across record types
As a mother, I want an admin-visible child history view showing time changes, observations, Judge summaries, and final decisions sorted by timestamp, so that I can review what happened and why.
- Acceptance Criteria:
  - [ ] An admin can view the four record types for a selected child in one history view (FR-044).
  - [ ] The history view is sorted by timestamp (FR-044).
- References: FR-044

## Dependencies (Epic-Level)
- Hard Blocking Dependencies: None identified.
- Soft Dependencies: None identified.
- External Dependencies (out of scope): None identified.

---

## EPIC-009: Child Views & Privacy
**Derived from:** FR-038, FR-039, FR-040, NFR-003

**Strategic Goal:**
Provide child-understandable views of child-relevant status while enforcing default privacy boundaries for admin observations.

**Epic Definition of Done:**
- [ ] Child can view own remaining time, schedule, submitted requests, and final decision summaries (FR-038)
- [ ] Default privacy prevents child viewing raw admin observations (FR-039)
- [ ] Configurable observation visibility exists only as an optional/deferred capability (FR-040)
- [ ] Child-facing presentation is understandable (clear language + HH:MM time + role-filtered scope) (NFR-003)
- [ ] No story introduces technology choices or implementation methods

## Risk / Assumption Field
None identified.

## User Stories

### US-009-01: Child views own status and decision summaries
As a child user, I want to view my remaining time, schedule, my submitted requests, and final decision summaries, so that I can understand my status and outcomes affecting me.
- Acceptance Criteria:
  - [ ] Child view includes only the child’s own time balance, weekly schedule, request list with status, and linked final decision summaries (FR-038).
  - [ ] Display uses HH:MM time and clear, non-jargon language suitable for children (FR-038).
- References: FR-038

### US-009-02: Hide raw admin observations from children by default
As a mother, I want the system to prevent child users from viewing raw parent/admin observations by default, so that administrative notes remain parent-only in v1.
- Acceptance Criteria:
  - [ ] Child users do not see raw administrative observations in their history view by default (FR-039).
  - [ ] Child users see only child observations (self/peer) and final decision summaries (FR-039).
- References: FR-039

### US-009-03: Configurable visibility as an optional capability
As a mother, I want a configurable visibility setting to exist as an optional capability (not required for v1), so that observation-related visibility could be adjusted in a future enhancement without changing default v1 behavior.
- Acceptance Criteria:
  - [ ] An admin can change a visibility setting affecting whether specified observation-related records are visible to child users (FR-040).
  - [ ] If the setting is not implemented for v1, the default behavior remains role-based visibility per FR-039 (FR-040).
- References: FR-040

### US-009-04: Child-understandable presentation constraints
As a child user, I want child-facing information to be understandable by children, so that I can interpret my time and decisions without administrative jargon.
- Acceptance Criteria:
  - [ ] Child view exposes only the child-relevant categories defined by FR-038/FR-039 and no admin-only controls (NFR-003).
  - [ ] Time is displayed in HH:MM consistently across child views (NFR-003).
- References: NFR-003

## Dependencies (Epic-Level)
- Hard Blocking Dependencies: None identified.
- Soft Dependencies: EPIC-008 ⟹ EPIC-009 (privacy filtering depends on available record types and visibility rules).
- External Dependencies (out of scope): None identified.

---

## EPIC-010: Rules, Decisions & Parent Authority
**Derived from:** FR-031, FR-032, FR-033, FR-035, FR-036, FR-046, FR-105, NFR-005, NFR-006, NFR-007

**Strategic Goal:**
Support household rules and decision governance with mother final approval for high-impact actions, bounded low-risk automation, decision reversals, and trusted immutable history.

**Epic Definition of Done:**
- [ ] Household rules are supported in the form defined by the PRD (FR-031, FR-032, FR-033)
- [ ] High-impact actions require explicit mother approval (FR-035, FR-105)
- [ ] Low-risk actions can auto-execute when matching pre-approved rules and are logged (FR-036)
- [ ] Decision reversal exists and retains original + reversal history (FR-046)
- [ ] Trusted history retains immutable records; reversals create new records (NFR-005)
- [ ] Rules can evolve without deleting prior decisions (NFR-006)
- [ ] No advanced security/auth complexity beyond basic roles is required for v1 (NFR-007)
- [ ] No story introduces technology choices or implementation methods

## Risk / Assumption Field
None identified.

## User Stories

### US-010-01: Define household rules
As a mother, I want to define household rules in the system, so that session governance, evaluations, and decisions can be applied consistently.
- Acceptance Criteria:
  - [ ] The system supports household rules in the format described by the PRD (FR-031).
  - [ ] Rules are available for use by decision flows that depend on them (FR-031).
- References: FR-031

### US-010-02: Organize rules by severity
As a mother, I want rules to be organized by severity, so that consequences and decisions can be interpreted consistently.
- Acceptance Criteria:
  - [ ] Rules can be organized by severity as described in the PRD (FR-032).
  - [ ] Severity organization is reflected when rules are reviewed and applied in decision context (FR-032).
- References: FR-032

### US-010-03: Support reward and penalty rules
As a mother, I want the system to support reward and penalty rules, so that behavior can influence decisions and recommendations in a consistent way.
- Acceptance Criteria:
  - [ ] The system supports reward and penalty rules as described in the PRD (FR-033).
  - [ ] Stored rule definitions are retrievable for review in household governance workflows (FR-033).
- References: FR-033

### US-010-04: Require explicit mother approval for high-impact actions
As a mother, I want explicit mother approval to be required for all high-impact actions, so that the final authority constraint is enforced.
- Acceptance Criteria:
  - [ ] Any high-impact action affecting time balance, session approval, or recorded consequence does not execute until a mother approval event is recorded (FR-035).
  - [ ] Mother approvals are recorded with timestamp and actor identity (FR-035).
- References: FR-035

### US-010-05: Auto-execute low-risk actions and log them
As a mother, I want low-risk actions that match pre-approved rules to execute without an explicit approval step but still be logged, so that routine governance is low-friction yet auditable.
- Acceptance Criteria:
  - [ ] Low-risk actions that align with configured household rules execute without requiring a mother approval event (FR-036).
  - [ ] Executed low-risk actions are logged with timestamp and actor for audit (FR-036).
- References: FR-036

### US-010-06: Reverse a recorded decision without deleting history
As a mother, I want to reverse a previously recorded decision while keeping both the original and reversal visible, so that household history remains trustworthy and corrections are auditable.
- Acceptance Criteria:
  - [ ] Mother can select a prior decision and create a reversal action linked to the original with a reason (FR-046).
  - [ ] Both original and reversal remain visible in history (FR-046).
- References: FR-046

### US-010-07: Enforce mother final authority with father as proxy
As a mother, I want the system to enforce mother as final authority while allowing father to act as proxy when needed and be overridden later, so that household authority boundaries are clear and recorded.
- Acceptance Criteria:
  - [ ] Father decisions can be overridden by mother later, and both are recorded with actor and timestamp (FR-105).
  - [ ] There is no “unavailable” status requirement; mother retains final veto authority at all times (FR-105).
- References: FR-105

### US-010-08: Preserve trusted immutable history
As a mother, I want the system to preserve trust in household history with immutable timestamped records of state-changing actions, so that the audit trail is reliable.
- Acceptance Criteria:
  - [ ] State-changing actions result in stored records with timestamp and actor (NFR-005).
  - [ ] Records are immutable; reversals create new records rather than deleting originals (NFR-005).
- References: NFR-005

### US-010-09: Rules evolve without deleting prior decisions
As a mother, I want household rules to evolve over time without deleting prior recorded decisions, so that past history remains accessible and meaningful.
- Acceptance Criteria:
  - [ ] Rules can be updated while prior decision records remain accessible and unchanged (NFR-006).
  - [ ] Decisions retain sufficient context to understand what rule basis applied at decision time (NFR-006).
- References: NFR-006

### US-010-10: No advanced security complexity required in v1
As a mother, I want the system to rely on basic role-based separation without requiring advanced security or compliance complexity in v1, so that the initial version remains simple and aligned with PRD scope.
- Acceptance Criteria:
  - [ ] The system does not require advanced security/compliance controls beyond the mother/father/child separation described in the PRD (NFR-007).
  - [ ] Core behaviors are enforced via role-based permissions as defined (NFR-007).
- References: NFR-007

## Dependencies (Epic-Level)
- Hard Blocking Dependencies: EPIC-010 → EPIC-006 (Judge requires household rules as input for decisions).
- Soft Dependencies: None identified.
- External Dependencies (out of scope): None identified.

---

# DEPENDENCIES

## Hard Blocking Dependencies
- EPIC-001 → EPIC-002: Child profiles exist before schedules can be defined.
- EPIC-002 → EPIC-003: Day-based schedule resolution required for daily availability and balance behavior.
- EPIC-003 → EPIC-004: Session governance depends on availability/balance/consumption concepts.
- EPIC-005 → EPIC-006: Requests/cases require Judge evaluation capabilities and stored summaries.
- EPIC-010 → EPIC-006: Judge requires household rules as input for decisions.

## Soft Dependencies
- EPIC-008 ⟹ EPIC-005: History/record types support request/case auditability.
- EPIC-008 ⟹ EPIC-009: Child view privacy benefits from established record types and visibility rules.

## External Dependencies
None identified.

---

# ASSUMPTIONS & OPEN QUESTIONS

## Unresolved [ASSUMPTION] Items from PRD Section 4A
None identified.

## Unresolved [THRESHOLD NEEDED] Items from PRD Section 4A
None identified.

## Open Questions / Decomposition Conflicts

### Logical Conflicts
None identified.

### Missing Information
- FR-019 includes “[PLACEHOLDER: content-filter policy to be defined in implementation]” which affects how “heavy content filtered at display time” is defined and tested (impacts: EPIC-008, EPIC-009).
- PRD note: “CLARIFICATION NEEDED FOR EPIC-006: FR-101 reasoning trail detail” which affects what level of Judge reasoning detail is exposed to mother (impacts: EPIC-006).

### Out-of-Scope Dependencies
None identified.

### Persona / Scope Anomalies
None identified.

---

# COVERAGE MATRIX

## PRD Requirements → Epic Mapping
Status legend: ✓ Covered / ⚠ Partial / ✗ Uncovered

| PRD ID | Requirement | Epic ID | Status |
| --- | --- | --- | --- |
| FR-001 | Single household boundary | EPIC-001 | ✓ |
| FR-002 | Roles: mother/father/child | EPIC-001 | ✓ |
| FR-003 | Admin create/edit child profiles | EPIC-001 | ✓ |
| FR-004 | Profile picture | EPIC-001 | ✓ |
| FR-005 | Weekly schedule per child (HH:MM) | EPIC-002 | ✓ |
| FR-006 | Replicate schedule forward | EPIC-002 | ✓ |
| FR-007 | Day-based schedule; Mon–Sun week | EPIC-002 | ✓ |
| FR-008 | Track allowed + consumed | EPIC-003 | ✓ |
| FR-009 | Auto-deduct in sessions; 10-min updates; retroactive start | EPIC-003 | ✓ |
| FR-010 | Carryover within week; expire Sunday | EPIC-002 | ✓ |
| FR-011 | Admin adjust balance with reason | EPIC-003 | ✓ |
| FR-012 | Negative balances allowed | EPIC-003 | ✓ |
| FR-013 | Debt resets weekly (Mon start) | EPIC-003 | ✓ |
| FR-014 | Auto-approve normal sessions (9–9; schedule; sufficient time) | EPIC-004 | ✓ |
| FR-015 | Exceptional sessions route to Judge; mother approval required | EPIC-004 | ✓ |
| FR-016 | Child submits time requests | EPIC-005 | ✓ |
| FR-017 | Judge evaluates request before mother decision | EPIC-005 | ✓ |
| FR-018 | Admin observations | EPIC-008 | ✓ |
| FR-019 | Child self/peer observations; heavy content filter placeholder | EPIC-008 | ✓ |
| FR-020 | Observations free text | EPIC-008 | ✓ |
| FR-021 | Positive/negative observations | EPIC-008 | ✓ |
| FR-022 | Separate record types | EPIC-008 | ✓ |
| FR-023 | Admin sends case to Judge | EPIC-005 | ✓ |
| FR-024 | Mother voice commands interpreted | EPIC-007 | ✓ |
| FR-025 | Direct command entry | EPIC-007 | ✓ |
| FR-026 | Clarify ambiguous/unsupported voice | EPIC-007 | ✓ |
| FR-027 | Confirm interpreted voice intent | EPIC-007 | ✓ |
| FR-028 | Judge broader than time | EPIC-005 | ✓ |
| FR-029 | Judge data access scope (7 categories) | EPIC-006 | ✓ |
| FR-030 | Judge recommends and may propose exact actions | EPIC-005 | ✓ |
| FR-031 | Natural language household rules | EPIC-010 | ✓ |
| FR-032 | Rules organized by severity | EPIC-010 | ✓ |
| FR-033 | Reward and penalty rules | EPIC-010 | ✓ |
| FR-034 | Store Judge evaluation summary | EPIC-006 | ✓ |
| FR-035 | Mother approval for high-impact actions | EPIC-010 | ✓ |
| FR-036 | Auto-execute low-risk actions | EPIC-010 | ✓ |
| FR-037 | Record final approved decision | EPIC-005 | ✓ |
| FR-038 | Child can view own status | EPIC-009 | ✓ |
| FR-039 | Hide raw admin observations from children | EPIC-009 | ✓ |
| FR-040 | Configurable visibility (deferred) | EPIC-009 | ✓ |
| FR-041 | Log all submitted commands | EPIC-008 | ✓ |
| FR-042 | Log all time changes | EPIC-008 | ✓ |
| FR-043 | Log all final decisions | EPIC-008 | ✓ |
| FR-044 | Admin visible child history | EPIC-008 | ✓ |
| FR-045 | Stop state enforcement (no device blocking) | EPIC-004 | ✓ |
| FR-046 | Decision reversal | EPIC-010 | ✓ |
| FR-098 | Judge is AI-based with required access | EPIC-006 | ✓ |
| FR-099 | Judge produces recommendations/proposed actions | EPIC-006 | ✓ |
| FR-100 | No autonomous Judge execution; mother approval | EPIC-006 | ✓ |
| FR-101 | Judge evaluates requests/sessions/broader cases | EPIC-006 | ✓ |
| FR-102 | Judge configured with rules before decisions | EPIC-006 | ✓ |
| FR-103 | Six supported voice command types | EPIC-007 | ✓ |
| FR-104 | High-impact vs low-risk classification | EPIC-004 | ✓ |
| FR-105 | Mother final authority; father proxy | EPIC-010 | ✓ |
| FR-118 | Denied request escalation is manual | EPIC-005 | ✓ |
| NFR-001 | Persist all records across sessions | EPIC-008 | ⚠ |
| NFR-002 | Web-accessible UI | EPIC-009 | ⚠ |
| NFR-003 | Child-understandable views | EPIC-009 | ✓ |
| NFR-004 | Low-maintenance operation (design guidance) | EPIC-002 | ⚠ |
| NFR-005 | Trusted immutable history | EPIC-010 | ✓ |
| NFR-006 | Rules evolve without history loss | EPIC-010 | ✓ |
| NFR-007 | No advanced security complexity required in v1 | EPIC-010 | ✓ |

---

# CONTEXT.md UPDATE

```
# CONTEXT.md — Development Pipeline State

## Pipeline Stage
Current Stage: EPIC — Decomposition
Next Stage: MDAP — Module Design and Action Planning
Next Stage: Architecture creation
Next Stage: Folder structure definition

## Canonical Scope Summary
Total In-Scope Requirements: 52 FRs, 7 NFRs
Total Epics Generated: 10

## Assumption & Threshold Status
[ASSUMPTION] Items Carried Forward: 0
[THRESHOLD NEEDED] Items Carried Forward: 0
Assumptions Resolved During EPIC Phase: 0

## List of Unresolved [ASSUMPTION] Items
None identified.

## List of Unresolved [THRESHOLD NEEDED] Items
None identified.

## Confirmed Constraints
- Single household only (impacts Epics: EPIC-001 through EPIC-010)
- Mother final authority for high-impact actions; father is proxy (impacts Epics: EPIC-004, EPIC-005, EPIC-006, EPIC-010)
- First version is administrative tracking/governance only (impacts Epics: EPIC-001 through EPIC-010)
- No direct device blocking; uses system-state enforcement (FR-045) (impacts Epics: EPIC-004)
- Voice command scope: mother-only in v1 (FR-103) (impacts Epics: EPIC-007)
- Session hours: 9 AM to 9 PM allowed window (impacts Epics: EPIC-004)
- Time unit: HH:MM display (minutes internal) (impacts Epics: EPIC-002, EPIC-003, EPIC-009)
- Week boundary: Monday–Sunday (impacts Epics: EPIC-002, EPIC-003)
- Balance update: Every 10 minutes during active session (impacts Epics: EPIC-003)
- Debt reset: Weekly (Monday start with full scheduled balance) (impacts Epics: EPIC-003)
- Unified time balance (gaming + screen time combined) (impacts Epics: EPIC-003, EPIC-009)
- Request escalation: Manual by admin, not automatic (FR-118) (impacts Epics: EPIC-005)

## Key Dependencies Discovered
**External Blocking Dependencies:**
None identified.

**Out-of-Scope Dependencies:**
None identified.
```

---

# 5A — PHASE TRANSITION NOTE FOR MDAP

## 5A.1 — Epic Summary List
```
EPIC-001: Household & User Management — Enable household admins to create, manage, and organize family user accounts
EPIC-002: Scheduling & Time Allocation
EPIC-003: Time Balance & Debt Management
EPIC-004: Session Governance
EPIC-005: Child Time Requests & Case Management
EPIC-006: The Judge System
EPIC-007: Voice & Direct Command Interface
EPIC-008: Observations & History
EPIC-009: Child Views & Privacy
EPIC-010: Rules, Decisions & Parent Authority
```

## 5A.2 — Coverage Matrix
| PRD ID | Requirement | Epic ID | Status |
| --- | --- | --- | --- |
| FR-001 | Single household boundary | EPIC-001 | ✓ |
| FR-002 | Roles: mother/father/child | EPIC-001 | ✓ |
| FR-003 | Admin create/edit child profiles | EPIC-001 | ✓ |
| FR-004 | Profile picture | EPIC-001 | ✓ |
| FR-005 | Weekly schedule per child (HH:MM) | EPIC-002 | ✓ |
| FR-006 | Replicate schedule forward | EPIC-002 | ✓ |
| FR-007 | Day-based schedule; Mon–Sun week | EPIC-002 | ✓ |
| FR-008 | Track allowed + consumed | EPIC-003 | ✓ |
| FR-009 | Auto-deduct in sessions; 10-min updates; retroactive start | EPIC-003 | ✓ |
| FR-010 | Carryover within week; expire Sunday | EPIC-002 | ✓ |
| FR-011 | Admin adjust balance with reason | EPIC-003 | ✓ |
| FR-012 | Negative balances allowed | EPIC-003 | ✓ |
| FR-013 | Debt resets weekly (Mon start) | EPIC-003 | ✓ |
| FR-014 | Auto-approve normal sessions (9–9; schedule; sufficient time) | EPIC-004 | ✓ |
| FR-015 | Exceptional sessions route to Judge; mother approval required | EPIC-004 | ✓ |
| FR-016 | Child submits time requests | EPIC-005 | ✓ |
| FR-017 | Judge evaluates request before mother decision | EPIC-005 | ✓ |
| FR-018 | Admin observations | EPIC-008 | ✓ |
| FR-019 | Child self/peer observations; heavy content filter placeholder | EPIC-008 | ✓ |
| FR-020 | Observations free text | EPIC-008 | ✓ |
| FR-021 | Positive/negative observations | EPIC-008 | ✓ |
| FR-022 | Separate record types | EPIC-008 | ✓ |
| FR-023 | Admin sends case to Judge | EPIC-005 | ✓ |
| FR-024 | Mother voice commands interpreted | EPIC-007 | ✓ |
| FR-025 | Direct command entry | EPIC-007 | ✓ |
| FR-026 | Clarify ambiguous/unsupported voice | EPIC-007 | ✓ |
| FR-027 | Confirm interpreted voice intent | EPIC-007 | ✓ |
| FR-028 | Judge broader than time | EPIC-005 | ✓ |
| FR-029 | Judge data access scope (7 categories) | EPIC-006 | ✓ |
| FR-030 | Judge recommends and may propose exact actions | EPIC-005 | ✓ |
| FR-031 | Natural language household rules | EPIC-010 | ✓ |
| FR-032 | Rules organized by severity | EPIC-010 | ✓ |
| FR-033 | Reward and penalty rules | EPIC-010 | ✓ |
| FR-034 | Store Judge evaluation summary | EPIC-006 | ✓ |
| FR-035 | Mother approval for high-impact actions | EPIC-010 | ✓ |
| FR-036 | Auto-execute low-risk actions | EPIC-010 | ✓ |
| FR-037 | Record final approved decision | EPIC-005 | ✓ |
| FR-038 | Child can view own status | EPIC-009 | ✓ |
| FR-039 | Hide raw admin observations from children | EPIC-009 | ✓ |
| FR-040 | Configurable visibility (deferred) | EPIC-009 | ✓ |
| FR-041 | Log all submitted commands | EPIC-008 | ✓ |
| FR-042 | Log all time changes | EPIC-008 | ✓ |
| FR-043 | Log all final decisions | EPIC-008 | ✓ |
| FR-044 | Admin visible child history | EPIC-008 | ✓ |
| FR-045 | Stop state enforcement (no device blocking) | EPIC-004 | ✓ |
| FR-046 | Decision reversal | EPIC-010 | ✓ |
| FR-098 | Judge is AI-based with required access | EPIC-006 | ✓ |
| FR-099 | Judge produces recommendations/proposed actions | EPIC-006 | ✓ |
| FR-100 | No autonomous Judge execution; mother approval | EPIC-006 | ✓ |
| FR-101 | Judge evaluates requests/sessions/broader cases | EPIC-006 | ✓ |
| FR-102 | Judge configured with rules before decisions | EPIC-006 | ✓ |
| FR-103 | Six supported voice command types | EPIC-007 | ✓ |
| FR-104 | High-impact vs low-risk classification | EPIC-004 | ✓ |
| FR-105 | Mother final authority; father proxy | EPIC-010 | ✓ |
| FR-118 | Denied request escalation is manual | EPIC-005 | ✓ |
| NFR-001 | Persist all records across sessions | EPIC-008 | ⚠ |
| NFR-002 | Web-accessible UI | EPIC-009 | ⚠ |
| NFR-003 | Child-understandable views | EPIC-009 | ✓ |
| NFR-004 | Low-maintenance operation (design guidance) | EPIC-002 | ⚠ |
| NFR-005 | Trusted immutable history | EPIC-010 | ✓ |
| NFR-006 | Rules evolve without history loss | EPIC-010 | ✓ |
| NFR-007 | No advanced security complexity required in v1 | EPIC-010 | ✓ |

## 5A.3 — Unresolved [ASSUMPTION] & [THRESHOLD NEEDED] Items
```
Unresolved [ASSUMPTION] Items:
None identified.

Unresolved [THRESHOLD NEEDED] Items:
None identified.
```

## 5A.4 — Inter-Epic Dependencies
```
Hard Blocking Dependencies:
EPIC-001 → EPIC-002: Child profiles exist before schedules can be defined
EPIC-002 → EPIC-003: Day-based schedule resolution required for daily availability and balance behavior
EPIC-003 → EPIC-004: Session governance depends on availability/balance/consumption concepts
EPIC-005 → EPIC-006: Requests/cases require Judge evaluation capabilities and stored summaries
EPIC-010 → EPIC-006: Judge requires household rules as input for decisions

Soft Dependencies:
EPIC-008 ⟹ EPIC-005: History/record types support request/case auditability
EPIC-008 ⟹ EPIC-009: Child view privacy benefits from established record types and visibility rules

External Dependencies:
None identified.
```

## 5A.5 — Open Questions / Conflicts Discovered During EPIC
```
Logical Conflicts:
None identified.

Missing Information:
- FR-019 placeholder: define content-filter policy for “heavy content filtered at display time” (impacts: EPIC-008, EPIC-009)
- PRD note for EPIC-006/FR-101: clarify level of “reasoning trail” detail exposed to mother (impacts: EPIC-006)

Out-of-Scope Dependencies:
None identified.

Persona / Scope Anomalies:
None identified.
```

## 5A.6 — Module Domain Mapping (Optional Hint for MDAP)
None identified.

---

## RECOMMENDATIONS BEFORE MDAP HANDOFF
- **Adopt the docs output locations (if your next prompts require them)**:
  - Generate a copy of this Epic document under `/docs/epics/` in the format your downstream prompts expect.
  - Create a standalone `/docs/5A-PHASE-TRANSITION-NOTE.md` containing the 5A section (for MDAP input anchoring).
  - Update `/docs/CONTEXT.md` by replacing Section 4B with the `# CONTEXT.md UPDATE` block (so MDAP consumes a single canonical context file in `/docs/`).
- **Resolve MDAP-blocking “Missing Information” items early**:
  - FR-019 placeholder content-filter policy (impacts: EPIC-008/EPIC-009) — define testable display-time filtering behavior.
  - PRD note on FR-101 “reasoning trail” detail exposure (impacts: EPIC-006) — clarify what level of detail is required beyond the stored summary in FR-034.
- **Treat ⚠ items in the coverage matrix as MDAP focus areas**:
  - NFR-001 (persistence), NFR-002 (web-accessible UI), NFR-004 (low-maintenance guidance) should be decomposed into explicit MDAP modules and acceptance tests without selecting a technology stack.

## MDAP Start Checklist
Before finalizing module design, resolve:
- [ ] FR-019: Define content-filter policy
- [ ] FR-101: Define Judge reasoning detail level
*** End of File

---

### EPIC-004: Session Governance (Derived from: FR-014, FR-015, FR-045, FR-104)
- **Strategic Goal:** Start and stop sessions using deterministic rules that classify normal vs. exceptional requests and enforce a system stop state without device blocking.
- **Risk/Assumption Field:** None identified.
- **Epic Definition of Done:**
  - [ ] Normal sessions auto-approve when schedule/time/hours conditions are met (FR-014)
  - [ ] Exceptional sessions route to Judge and require mother approval before starting (FR-015)
  - [ ] Stop state prevents continuation/new sessions without direct device blocking (FR-045)
  - [ ] High-impact vs. low-risk action classification is applied for session-related actions (FR-104)
- **User Stories**
  - As a child user, I want a normal session start to be automatically approved when it meets the schedule, available time, and 9:00 AM–9:00 PM rules, so that I can begin approved play without extra steps.
    - Acceptance Criteria:
      - [ ] A session request is auto-approved only when (a) scheduled day, (b) sufficient available time, and (c) start time within 9:00 AM–9:00 PM (FR-014).
      - [ ] The system records the auto-approval with timestamp (FR-014).
    - References: FR-014
  - As a mother, I want exceptional session requests (non-scheduled day, insufficient time, or outside 9:00 AM–9:00 PM) to be routed for Judge evaluation and held until mother approval, so that exceptions are governed consistently.
    - Acceptance Criteria:
      - [ ] Any session request that violates at least one of the exceptional conditions is flagged exceptional and routed to the Judge (FR-015).
      - [ ] An exceptional session does not start until a mother approval event is recorded (FR-015).
    - References: FR-015
  - As a mother, I want to apply an administrative stop state to a child, so that active sessions are stopped and new sessions cannot start until the stop is cleared.
    - Acceptance Criteria:
      - [ ] When stop state is applied, the system marks any active session as stopped (FR-045).
      - [ ] While stop state is active, the system prevents starting a new session for that child until cleared by an administrator (FR-045).
    - References: FR-045
  - As a mother, I want the system to classify actions as high-impact or low-risk according to the PRD definitions, so that actions requiring mother approval are gated appropriately.
    - Acceptance Criteria:
      - [ ] The system classifies time adjustments and Judge-proposed actions as high-impact and requires mother approval before execution (FR-104).
      - [ ] The system classifies automatic session time consumption as low-risk and permits it to proceed without explicit mother approval step (FR-104).
    - References: FR-104

---

### EPIC-005: Child Time Requests & Case Management (Derived from: FR-016, FR-017, FR-023, FR-028, FR-030, FR-037, FR-118)
- **Strategic Goal:** Allow child time requests, route them through Judge evaluation, support admin-created cases, and record final decisions with traceability and manual escalation controls.
- **Risk/Assumption Field:** None identified.
- **Epic Definition of Done:**
  - [ ] Child can submit time requests (FR-016)
  - [ ] Requests generate Judge evaluation before final mother decision (FR-017)
  - [ ] Admin can create and submit cases for Judge evaluation (FR-023)
  - [ ] Cases support broader situations beyond time adjustments (FR-028)
  - [ ] Judge evaluations can recommend and propose exact actions (FR-030)
  - [ ] Final decisions are recorded with required fields and linkage (FR-037)
  - [ ] Denied request does not auto-escalate unless admin explicitly escalates (FR-118)
- **User Stories**
  - As a child user, I want to submit a request for additional time tied to my profile, so that I can ask for more time through the system.
    - Acceptance Criteria:
      - [ ] A child can submit a request associated with their own profile (FR-016).
      - [ ] The request appears in an admin review queue with timestamp, child identity, and requested time amount in HH:MM (FR-016).
    - References: FR-016
  - As a mother, I want each submitted child time request to generate a Judge evaluation before I record a final decision, so that decisions consider configured rules and history.
    - Acceptance Criteria:
      - [ ] A submitted time request generates a Judge evaluation entry with timestamp and reasoning (FR-017).
      - [ ] A final approve/reject/modify decision is recorded after the Judge evaluation exists (FR-017).
    - References: FR-017
  - As a father, I want to create a case from household information and submit it to the Judge, so that the Judge can evaluate broader situations beyond a single time request.
    - Acceptance Criteria:
      - [ ] An admin can create a case that references relevant household information and submit it for Judge evaluation (FR-023).
      - [ ] The case supports situations beyond time adjustments, such as rule interpretation or conflict resolution (FR-023).
    - References: FR-023
  - As a mother, I want the Judge to support recommendations on broader family governance situations (not only time), so that behavior and privilege questions can be evaluated consistently.
    - Acceptance Criteria:
      - [ ] A case evaluation can result in recommendations not limited to adding/removing time (FR-028).
      - [ ] The evaluation output is stored with timestamp and is reviewable by the mother (FR-028).
    - References: FR-028
  - As a mother, I want Judge evaluations to optionally propose exact actions (when applicable), so that I can review a concrete proposed action before approving.
    - Acceptance Criteria:
      - [ ] A Judge evaluation may contain a recommendation only or a recommendation plus a proposed exact action with parameters (FR-030).
      - [ ] Proposed exact actions do not execute until mother approval is recorded (see FR-100; execution gating is covered in EPIC-006) (FR-030).
    - References: FR-030
  - As a mother, I want the system to record a final decision state for each request or case, so that outcomes are reviewable with traceability.
    - Acceptance Criteria:
      - [ ] Final decision records include state (approved/denied/modified), final actor identity, decision summary, and timestamp (FR-037).
      - [ ] The decision record is linked to the originating request or case (FR-037).
    - References: FR-037
  - As a mother, I want a denied time request to remain a denial unless an admin explicitly escalates it, so that escalation is controlled and not automatic.
    - Acceptance Criteria:
      - [ ] Denying a time request records a final denial without automatically creating a case (FR-118).
      - [ ] Escalation to a case occurs only when an admin initiates it, and the created case is linked to the original request (FR-118).
    - References: FR-118

---

### EPIC-006: The Judge System (Derived from: FR-098, FR-099, FR-100, FR-101, FR-102, FR-029, FR-034)
- **Strategic Goal:** Provide an AI-based Judge evaluation capability with defined data access, recommendation output, and explicit non-autonomous execution requiring mother approval.
- **Risk/Assumption Field:**
  - Missing information flagged in PRD: “CLARIFICATION NEEDED FOR EPIC-006: FR-101: What level of detail should ‘reasoning trail’ expose to mother? (Full AI decision logic, summary explanation, or hybrid?)”
- **Epic Definition of Done:**
  - [ ] Judge exists as AI-based system with access to required household data categories (FR-098, FR-029)
  - [ ] Judge produces recommendations and may propose exact actions with stored reasoning summary (FR-099, FR-034)
  - [ ] Judge has no autonomous execution authority; mother approval required before actions apply (FR-100)
  - [ ] Judge applies household rules as input before rendering decisions (FR-102)
  - [ ] Judge supports evaluation scope including time requests, exceptional sessions, and broader cases (FR-101)
- **User Stories**
  - As a mother, I want the Judge to be an AI-based system with access to household rules, prior decisions, observations, time history, and child profiles, so that evaluations consider household context.
    - Acceptance Criteria:
      - [ ] The Judge can access the data categories required for evaluation as defined in the PRD (FR-098).
      - [ ] The Judge can reference those categories when producing an evaluation summary for a request/case (FR-098).
    - References: FR-098
  - As a mother, I want the Judge to have read-only access to schedules, time balances, observations, prior decisions, family rules, user identities, and command history, so that evaluations are based on complete in-scope records.
    - Acceptance Criteria:
      - [ ] Judge evaluation can reference each of the seven data categories listed in the PRD (FR-029).
      - [ ] Judge access to these categories is read-only for evaluation purposes (FR-029).
    - References: FR-029
  - As a mother, I want the Judge to produce recommendations and optionally propose exact actions with a stored reasoning summary, so that I can review the basis of recommendations over time.
    - Acceptance Criteria:
      - [ ] Judge evaluation output includes a recommendation and may include a proposed exact action (FR-099).
      - [ ] Each Judge evaluation is stored with timestamp and a reasoning summary (FR-099).
    - References: FR-099
  - As a mother, I want the system to prevent any Judge-proposed action from executing until I approve it, so that mother retains final authority over high-impact actions.
    - Acceptance Criteria:
      - [ ] A Judge-proposed action does not execute until an explicit mother approval event is recorded (FR-100).
      - [ ] The mother can reject or modify the Judge’s proposal before recording a final decision (FR-100).
    - References: FR-100
  - As a mother, I want the Judge to support evaluations for time requests, exceptional sessions, and broader household cases (behavior, privileges, patterns), so that Judge use is not limited to time adjustments.
    - Acceptance Criteria:
      - [ ] The system supports invoking the Judge for child time requests (FR-016/FR-017), exceptional sessions (FR-015), and admin-submitted cases (FR-023) (FR-101).
      - [ ] Judge evaluations may include recommendations beyond time adjustments, consistent with PRD scope (FR-101).
    - References: FR-101
  - As a mother, I want the Judge to apply the configured household rules as input before rendering decisions, so that recommendations are consistent with household policy.
    - Acceptance Criteria:
      - [ ] The Judge receives the current household rules as input data for evaluations (FR-102).
      - [ ] When rules change, subsequent Judge evaluations use the updated rule set (FR-102).
    - References: FR-102
  - As a mother, I want the system to store a summary of each Judge evaluation linked to the related request or case, so that I can review what the Judge recommended and why.
    - Acceptance Criteria:
      - [ ] Each Judge evaluation stores a summary with timestamp, recommendation, proposed action (if any), and reasoning outline (FR-034).
      - [ ] The stored summary is linked to the related request or case (FR-034).
    - References: FR-034

---

### EPIC-007: Voice & Direct Command Interface (Derived from: FR-024, FR-025, FR-026, FR-027, FR-103)
- **Strategic Goal:** Provide mother-only voice commands and equivalent direct command entry with intent confirmation, ambiguity handling, and support for the six command types defined in the PRD.
- **Risk/Assumption Field:** None identified.
- **Epic Definition of Done:**
  - [ ] Mother voice input can be interpreted into supported actions or information requests (FR-024)
  - [ ] Supported commands can be entered directly without voice (FR-025)
  - [ ] Unsupported/ambiguous voice commands do not execute and trigger clarification (FR-026)
  - [ ] System confirms interpreted intent before/during execution flow per PRD (FR-027)
  - [ ] Six supported command types exist (Types 1–6) (FR-103)
- **User Stories**
  - As a mother, I want to submit voice commands that are transcribed and interpreted into supported actions or information requests, so that I can operate the system hands-free.
    - Acceptance Criteria:
      - [ ] The system provides a voice input interface, transcribes audio, and processes the transcription to match supported actions/queries (FR-024).
      - [ ] The system routes the command to the appropriate supported handler when matched (FR-024).
    - References: FR-024
  - As a mother, I want to enter supported commands directly without voice, so that I can perform the same actions via the UI.
    - Acceptance Criteria:
      - [ ] Supported commands can be submitted as direct system input (text or form) (FR-025).
      - [ ] Direct input follows the same business rules as the corresponding voice command action (FR-025).
    - References: FR-025
  - As a mother, I want unsupported or ambiguous voice commands to trigger a clarification instead of executing, so that no unintended state changes occur.
    - Acceptance Criteria:
      - [ ] When a voice command cannot be mapped to a supported action or is ambiguous, no state-changing action is recorded (FR-026).
      - [ ] The system returns a clarification request with options for the mother to choose from (FR-026).
    - References: FR-026
  - As a mother, I want the system to confirm what it understood from my command before finalizing high-impact actions, so that I can prevent incorrect execution.
    - Acceptance Criteria:
      - [ ] The system returns an interpretation response describing what was understood prior to finalizing any high-impact action (FR-027).
      - [ ] For low-risk commands, the system may proceed but still logs the interpretation (FR-027).
    - References: FR-027
  - As a mother, I want the system to support the six PRD-defined command types (time adjustment, observation log, Judge request, request decision, session control, information query), so that voice and direct input cover the expected command model.
    - Acceptance Criteria:
      - [ ] All six command types can be invoked via voice or direct input (FR-103).
      - [ ] Ambiguous commands return clarification options rather than executing (FR-103).
    - References: FR-103

---

### EPIC-008: Observations & History (Derived from: FR-018, FR-019, FR-020, FR-021, FR-022, FR-041, FR-042, FR-043, FR-044)
- **Strategic Goal:** Record observations and a durable history of commands, time changes, Judge summaries, and final decisions, with clear record types and admin visibility.
- **Risk/Assumption Field:**
  - Placeholder in PRD: FR-019 includes “[PLACEHOLDER: content-filter policy to be defined in implementation]” for heavy content filtering applied at display time.
- **Epic Definition of Done:**
  - [ ] Admin observations supported (FR-018)
  - [ ] Child self + peer observations supported with heavy content filtered at display time per placeholder policy (FR-019)
  - [ ] Observations are free text and can be positive/negative (FR-020, FR-021)
  - [ ] Observations/cases/Judge summaries/final decisions stored as distinct record types (FR-022)
  - [ ] Log all commands; log all time changes; log all final decisions (FR-041, FR-042, FR-043)
  - [ ] Admin can view full child history across record types (FR-044)
- **User Stories**
  - As a father, I want to create an observation linked to a specific child with actor identity, date, and time, so that relevant events are recorded as part of household history.
    - Acceptance Criteria:
      - [ ] An admin can create an observation linked to one child and save it (FR-018).
      - [ ] The observation includes text content, actor identity, date, and time (FR-018).
    - References: FR-018
  - As a child user, I want to create observations about myself or a peer sibling, so that I can contribute my perspective to the household record.
    - Acceptance Criteria:
      - [ ] A child can save an observation about themselves or another child in the household (FR-019).
      - [ ] Child observations appear in system history immediately without moderation; heavy content may be filtered at display time per the PRD placeholder policy (FR-019).
    - References: FR-019
  - As an administrative user, I want observations to be stored as free-text entries, so that recording does not require predefined categories.
    - Acceptance Criteria:
      - [ ] Observation entries accept arbitrary text input (FR-020).
      - [ ] Saved observation text is persisted and retrievable in history (FR-020).
    - References: FR-020
  - As an administrative user, I want observations to support both positive and negative classification, so that history reflects different types of behavior records.
    - Acceptance Criteria:
      - [ ] An observation can be stored with a positive or negative classification (FR-021).
      - [ ] Both positive and negative observations appear in child history views for admins (FR-021).
    - References: FR-021
  - As a mother, I want the system to store observations, cases, Judge summaries, and final decisions as separate record types, so that history is unambiguous.
    - Acceptance Criteria:
      - [ ] The system persists each record type distinctly (observations, cases, Judge summaries, final decisions) (FR-022).
      - [ ] Each record identifies its type when viewed in history (FR-022).
    - References: FR-022
  - As a mother, I want every submitted command (voice or direct) to be logged with actor, timestamp, interpreted intent, and outcome, so that command activity is reviewable.
    - Acceptance Criteria:
      - [ ] Each submitted command generates a history entry containing actor, input mode, timestamp, interpreted intent, and resulting outcome state (FR-041).
      - [ ] Commands submitted via voice and direct input are both logged (FR-041).
    - References: FR-041
  - As a mother, I want all time changes to be logged with actor, reason, and timestamp, so that time-affecting decisions are fully traceable.
    - Acceptance Criteria:
      - [ ] Each time adjustment record includes affected child, changed amount (HH:MM), actor identity, reason, date, and time (FR-042).
      - [ ] Automatic session consumption logs are distinguishable from manual adjustments (FR-042).
    - References: FR-042
  - As a mother, I want all final decisions to be logged with summary, actor, and timestamp and linked to their requests/cases, so that outcomes are traceable and reviewable.
    - Acceptance Criteria:
      - [ ] Each final decision record includes decision summary, final actor identity, date, and time (FR-043).
      - [ ] Decision records are cross-referenced to their related request or case (FR-043).
    - References: FR-043
  - As a mother, I want an admin-visible child history view showing time changes, observations, Judge summaries, and final decisions sorted by timestamp, so that I can review what happened and why.
    - Acceptance Criteria:
      - [ ] An admin can view the four record types for a selected child in one history view (FR-044).
      - [ ] The history view is sorted by timestamp (FR-044).
    - References: FR-044

---

### EPIC-009: Child Views & Privacy (Derived from: FR-038, FR-039, FR-040; NFR-003)
- **Strategic Goal:** Provide child-understandable views of child-relevant status while enforcing default privacy boundaries for admin observations.
- **Risk/Assumption Field:** None identified.
- **Epic Definition of Done:**
  - [ ] Child can view own remaining time, schedule, submitted requests, and final decision summaries (FR-038)
  - [ ] Default privacy prevents child viewing raw admin observations (FR-039)
  - [ ] Configurable observation visibility exists only as an optional/deferred capability (FR-040)
  - [ ] Child-facing presentation is understandable (clear language + HH:MM time + role-filtered scope) (NFR-003)
- **User Stories**
  - As a child user, I want to view my remaining time, schedule, my submitted requests, and final decision summaries, so that I can understand my status and outcomes affecting me.
    - Acceptance Criteria:
      - [ ] Child view includes only the child’s own time balance, weekly schedule, request list with status, and linked final decision summaries (FR-038).
      - [ ] Display uses HH:MM time and clear, non-jargon language suitable for children (FR-038).
    - References: FR-038
  - As a mother, I want the system to prevent child users from viewing raw parent/admin observations by default, so that administrative notes remain parent-only in v1.
    - Acceptance Criteria:
      - [ ] Child users do not see raw administrative observations in their history view by default (FR-039).
      - [ ] Child users see only child observations (self/peer) and final decision summaries (FR-039).
    - References: FR-039
  - As a mother, I want a configurable visibility setting to exist as an optional capability (not required for v1), so that observation-related visibility could be adjusted in a future enhancement without changing default v1 behavior.
    - Acceptance Criteria:
      - [ ] An admin can change a visibility setting affecting whether specified observation-related records are visible to child users (FR-040).
      - [ ] If the setting is not implemented for v1, the default behavior remains role-based visibility per FR-039 (FR-040).
    - References: FR-040
  - As a child user, I want child-facing information to be understandable by children, so that I can interpret my time and decisions without administrative jargon.
    - Acceptance Criteria:
      - [ ] Child view exposes only the child-relevant categories defined by FR-038/FR-039 and no admin-only controls (NFR-003).
      - [ ] Time is displayed in HH:MM consistently across child views (NFR-003).
    - References: NFR-003

---

### EPIC-010: Rules, Decisions & Parent Authority (Derived from: FR-031, FR-032, FR-033, FR-035, FR-036, FR-046, FR-105; NFR-005, NFR-006, NFR-007)
- **Strategic Goal:** Support household rules and decision governance with mother final approval for high-impact actions, bounded low-risk automation, decision reversals, and trusted immutable history.
- **Risk/Assumption Field:** None identified.
- **Epic Definition of Done:**
  - [ ] Household rules are supported in the form defined by the PRD (FR-031, FR-032, FR-033)
  - [ ] High-impact actions require explicit mother approval (FR-035, FR-105)
  - [ ] Low-risk actions can auto-execute when matching pre-approved rules and are logged (FR-036)
  - [ ] Decision reversal exists and retains original + reversal history (FR-046)
  - [ ] Trusted history retains immutable records; reversals create new records (NFR-005)
  - [ ] Rules can evolve without deleting prior decisions (NFR-006)
  - [ ] No advanced security/auth complexity beyond basic roles is required for v1 (NFR-007)
- **User Stories**
  - As a mother, I want to define household rules in the system, so that session governance, evaluations, and decisions can be applied consistently.
    - Acceptance Criteria:
      - [ ] The system supports household rules in the format described by the PRD (FR-031).
      - [ ] Rules are available for use by decision flows that depend on them (FR-031).
    - References: FR-031
  - As a mother, I want rules to be organized by severity, so that consequences and decisions can be interpreted consistently.
    - Acceptance Criteria:
      - [ ] Rules can be organized by severity as described in the PRD (FR-032).
      - [ ] Severity organization is reflected when rules are reviewed and applied in decision context (FR-032).
    - References: FR-032
  - As a mother, I want the system to support reward and penalty rules, so that behavior can influence decisions and recommendations in a consistent way.
    - Acceptance Criteria:
      - [ ] The system supports reward and penalty rules as described in the PRD (FR-033).
      - [ ] Stored rule definitions are retrievable for review in household governance workflows (FR-033).
    - References: FR-033
  - As a mother, I want explicit mother approval to be required for all high-impact actions, so that the final authority constraint is enforced.
    - Acceptance Criteria:
      - [ ] Any high-impact action affecting time balance, session approval, or recorded consequence does not execute until a mother approval event is recorded (FR-035).
      - [ ] Mother approvals are recorded with timestamp and actor identity (FR-035).
    - References: FR-035
  - As a mother, I want low-risk actions that match pre-approved rules to execute without an explicit approval step but still be logged, so that routine governance is low-friction yet auditable.
    - Acceptance Criteria:
      - [ ] Low-risk actions that align with configured household rules execute without requiring a mother approval event (FR-036).
      - [ ] Executed low-risk actions are logged with timestamp and actor for audit (FR-036).
    - References: FR-036
  - As a mother, I want to reverse a previously recorded decision while keeping both the original and reversal visible, so that household history remains trustworthy and corrections are auditable.
    - Acceptance Criteria:
      - [ ] Mother can select a prior decision and create a reversal action linked to the original with a reason (FR-046).
      - [ ] Both original and reversal remain visible in history (FR-046).
    - References: FR-046
  - As a mother, I want the system to enforce mother as final authority while allowing father to act as proxy when needed and be overridden later, so that household authority boundaries are clear and recorded.
    - Acceptance Criteria:
      - [ ] Father decisions can be overridden by mother later, and both are recorded with actor and timestamp (FR-105).
      - [ ] There is no “unavailable” status requirement; mother retains final veto authority at all times (FR-105).
    - References: FR-105
  - As a mother, I want the system to preserve trust in household history with immutable timestamped records of state-changing actions, so that the audit trail is reliable.
    - Acceptance Criteria:
      - [ ] State-changing actions result in stored records with timestamp and actor (NFR-005).
      - [ ] Records are immutable; reversals create new records rather than deleting originals (NFR-005).
    - References: NFR-005
  - As a mother, I want household rules to evolve over time without deleting prior recorded decisions, so that past history remains accessible and meaningful.
    - Acceptance Criteria:
      - [ ] Rules can be updated while prior decision records remain accessible and unchanged (NFR-006).
      - [ ] Decisions retain sufficient context to understand what rule basis applied at decision time (NFR-006).
    - References: NFR-006
  - As a mother, I want the system to rely on basic role-based separation without requiring advanced security or compliance complexity in v1, so that the initial version remains simple and aligned with PRD scope.
    - Acceptance Criteria:
      - [ ] The system does not require advanced security/compliance controls beyond the mother/father/child separation described in the PRD (NFR-007).
      - [ ] Core behaviors are enforced via role-based permissions as defined (NFR-007).
    - References: NFR-007

---

### Dependencies
- **Hard Blocking Dependencies (must sequence)**
  - EPIC-001 → EPIC-002: Child profiles must exist before per-child schedules can be defined (FR-003 depends on FR-002; scheduling depends on child profiles).
  - EPIC-002 → EPIC-003: Schedule-defined availability is a prerequisite for daily allowed vs. consumed tracking behavior (FR-008 depends on FR-007).
  - EPIC-003 → EPIC-004: Session governance relies on available-time concepts and consumption tracking (FR-014 depends on FR-007/FR-008; FR-009 interacts with sessions).
  - EPIC-005 → EPIC-006: Requests/cases require Judge evaluation capabilities and stored summaries (FR-017 depends on Judge evaluation; FR-034 links summaries).
  - EPIC-010 → EPIC-006: Judge application of rules requires household rules input (FR-102 depends on rules; rules are within EPIC-010 scope).
- **Soft Dependencies (can parallel)**
  - EPIC-008 ⟹ EPIC-005: History/record types benefit request/case flows but can be built in parallel so long as required records exist by integration time.
  - EPIC-009 ⟹ EPIC-008: Child-facing views depend on what is visible from history and privacy constraints; can be iterated after core record types exist.
- **External Dependencies (out of scope)**
  - None identified.

---

### Assumptions & Open Questions
- **Unresolved [ASSUMPTION] Items (with impacts):** None identified.
- **Unresolved [THRESHOLD NEEDED] Items (with missing threshold description):** None identified.
- **Logical Conflicts / Missing Information / Out-of-Scope Dependencies / Persona Anomalies**
  - Missing Information:
    - FR-019 includes “[PLACEHOLDER: content-filter policy to be defined in implementation]” which affects how “heavy content filtered at display time” is defined and tested (impacts: EPIC-008, EPIC-009).
    - PRD note: “CLARIFICATION NEEDED FOR EPIC-006: FR-101 reasoning trail detail” (impacts: EPIC-006; affects what is stored/shown as Judge reasoning beyond the required “summary” in FR-034).
  - Logical Conflicts: None identified.
  - Out-of-Scope Dependencies: None identified.
  - Persona / Scope Anomalies: None identified.

---

### Coverage Matrix
Status legend: ✓ Covered (explicit story) / ⚠ Partial (covered indirectly; needs MDAP attention) / ✗ Uncovered

| PRD ID | Requirement (short) | Epic ID | Status |
| --- | --- | --- | --- |
| FR-001 | Single household boundary | EPIC-001 | ✓ |
| FR-002 | Roles: mother/father/child | EPIC-001 | ✓ |
| FR-003 | Admin create/edit child profiles | EPIC-001 | ✓ |
| FR-004 | Profile picture | EPIC-001 | ✓ |
| FR-005 | Weekly schedule per child (HH:MM) | EPIC-002 | ✓ |
| FR-006 | Replicate schedule forward | EPIC-002 | ✓ |
| FR-007 | Day-based schedule; Mon–Sun week | EPIC-002 | ✓ |
| FR-008 | Track allowed + consumed | EPIC-003 | ✓ |
| FR-009 | Auto-deduct in sessions; 10-min updates; retroactive start | EPIC-003 | ✓ |
| FR-010 | Carryover within week; expire Sunday | EPIC-002 | ✓ |
| FR-011 | Admin adjust balance with reason | EPIC-003 | ✓ |
| FR-012 | Negative balances allowed | EPIC-003 | ✓ |
| FR-013 | Debt resets weekly (Mon start) | EPIC-003 | ✓ |
| FR-014 | Auto-approve normal sessions (9–9; schedule; sufficient time) | EPIC-004 | ✓ |
| FR-015 | Exceptional sessions route to Judge; mother approval required | EPIC-004 | ✓ |
| FR-016 | Child submits time requests | EPIC-005 | ✓ |
| FR-017 | Judge evaluates request before mother decision | EPIC-005 | ✓ |
| FR-018 | Admin observations | EPIC-008 | ✓ |
| FR-019 | Child self/peer observations; heavy content filtered (placeholder) | EPIC-008 | ✓ |
| FR-020 | Observations free text | EPIC-008 | ✓ |
| FR-021 | Positive/negative observations | EPIC-008 | ✓ |
| FR-022 | Separate record types: observation/case/Judge summary/decision | EPIC-008 | ✓ |
| FR-023 | Admin sends case to Judge | EPIC-005 | ✓ |
| FR-024 | Mother voice commands interpreted | EPIC-007 | ✓ |
| FR-025 | Direct command entry | EPIC-007 | ✓ |
| FR-026 | Unsupported/ambiguous voice requires clarification | EPIC-007 | ✓ |
| FR-027 | Confirm interpreted intent | EPIC-007 | ✓ |
| FR-028 | Judge broader than time | EPIC-005 | ✓ |
| FR-029 | Judge data access scope (7 categories) | EPIC-006 | ✓ |
| FR-030 | Judge recommends and may propose exact actions | EPIC-005 | ✓ |
| FR-031 | Natural language household rules | EPIC-010 | ✓ |
| FR-032 | Rules organized by severity | EPIC-010 | ✓ |
| FR-033 | Reward and penalty rules | EPIC-010 | ✓ |
| FR-034 | Store Judge evaluation summary | EPIC-006 | ✓ |
| FR-035 | Mother approval required for high-impact actions | EPIC-010 | ✓ |
| FR-036 | Auto-execute low-risk actions | EPIC-010 | ✓ |
| FR-037 | Record final approved decision | EPIC-005 | ✓ |
| FR-038 | Child can view own status | EPIC-009 | ✓ |
| FR-039 | Hide raw admin observations from children by default | EPIC-009 | ✓ |
| FR-040 | Configurable visibility (deferred) | EPIC-009 | ✓ |
| FR-041 | Log all submitted commands | EPIC-008 | ✓ |
| FR-042 | Log all time changes | EPIC-008 | ✓ |
| FR-043 | Log all final decisions | EPIC-008 | ✓ |
| FR-044 | Admin visible child history | EPIC-008 | ✓ |
| FR-045 | Stop state enforcement (no device blocking) | EPIC-004 | ✓ |
| FR-046 | Decision reversal | EPIC-010 | ✓ |
| FR-098 | Judge is AI-based with required access | EPIC-006 | ✓ |
| FR-099 | Judge produces recommendations/proposed actions | EPIC-006 | ✓ |
| FR-100 | Judge has no autonomous execution; mother approval | EPIC-006 | ✓ |
| FR-101 | Judge evaluates requests, sessions, and broader cases | EPIC-006 | ✓ |
| FR-102 | Judge configured with rules before decisions | EPIC-006 | ✓ |
| FR-103 | Six supported voice command types | EPIC-007 | ✓ |
| FR-104 | High-impact vs low-risk classification | EPIC-004 | ✓ |
| FR-105 | Mother final authority; father proxy; override recorded | EPIC-010 | ✓ |
| FR-118 | Denied request escalation is manual | EPIC-005 | ✓ |
| NFR-001 | Persist all records across sessions | EPIC-008 | ⚠ |
| NFR-002 | Web-accessible UI | EPIC-009 | ⚠ |
| NFR-003 | Child-understandable views | EPIC-009 | ✓ |
| NFR-004 | Low-maintenance operation (design guidance) | EPIC-002 | ⚠ |
| NFR-005 | Trusted immutable history | EPIC-010 | ✓ |
| NFR-006 | Rules evolve without history loss | EPIC-010 | ✓ |
| NFR-007 | No advanced security complexity required in v1 | EPIC-010 | ✓ |

Notes on ⚠ Partial:
- NFR-001, NFR-002, NFR-004 are captured as epic-level constraints/outcomes but will require MDAP-level decomposition into concrete modules/tests without choosing technology.

---

### CONTEXT.md Update Block
```
# CONTEXT.md — Development Pipeline State

## Pipeline Stage
Current Stage: EPIC — Decomposition
Next Stage: MDAP — Module Design and Action Planning
Next Stage: Architecture creation
Next Stage: Folder structure definition

## Canonical Scope Summary
Total In-Scope Requirements: 52 FRs, 7 NFRs
Total Epics Generated: 10

## Assumption & Threshold Status
[ASSUMPTION] Items Carried Forward: 0 (None identified in PRD Section 4A)
[THRESHOLD NEEDED] Items Carried Forward: 0 (None identified in PRD Section 4A)
Assumptions Resolved During EPIC Phase: 0

## List of Unresolved [ASSUMPTION] Items
None identified.

## List of Unresolved [THRESHOLD NEEDED] Items
None identified.

## Confirmed Constraints
- Single household only (impacts Epics: EPIC-001 through EPIC-010)
- Mother final authority for high-impact actions; father is proxy (impacts Epics: EPIC-004, EPIC-005, EPIC-006, EPIC-010)
- First version is administrative tracking/governance only (impacts Epics: EPIC-001 through EPIC-010)
- No direct device blocking; uses system-state enforcement (FR-045) (impacts Epics: EPIC-004)
- Voice command scope: mother-only in v1 (FR-103) (impacts Epics: EPIC-007)
- Session hours: 9 AM to 9 PM allowed window (impacts Epics: EPIC-004)
- Time unit: HH:MM display (minutes internal) (impacts Epics: EPIC-002, EPIC-003, EPIC-009)
- Week boundary: Monday–Sunday (impacts Epics: EPIC-002, EPIC-003)
- Balance update: Every 10 minutes during active session (impacts Epics: EPIC-003)
- Debt reset: Weekly (Monday start with full scheduled balance) (impacts Epics: EPIC-003)
- Unified time balance (gaming + screen time combined) (impacts Epics: EPIC-003, EPIC-009)
- Request escalation: Manual by admin, not automatic (FR-118) (impacts Epics: EPIC-005)

## Key Dependencies Discovered
**External Blocking Dependencies:**
None identified.

**Out-of-Scope Dependencies:**
None identified.
```

---

### 5A — Phase Transition Note for MDAP

**5A.1 — Epic Summary List**
```
EPIC-001: Household & User Management
EPIC-002: Scheduling & Time Allocation
EPIC-003: Time Balance & Debt Management
EPIC-004: Session Governance
EPIC-005: Child Time Requests & Case Management
EPIC-006: The Judge System
EPIC-007: Voice & Direct Command Interface
EPIC-008: Observations & History
EPIC-009: Child Views & Privacy
EPIC-010: Rules, Decisions & Parent Authority
```

**5A.2 — Coverage Matrix**
See “Coverage Matrix” section above.

**5A.3 — Unresolved [ASSUMPTION] & [THRESHOLD NEEDED] Items**
```
Unresolved [ASSUMPTION] Items:
None identified.

Unresolved [THRESHOLD NEEDED] Items:
None identified.
```

**5A.4 — Inter-Epic Dependencies**
```
Hard Blocking Dependencies:
EPIC-001 → EPIC-002: Child profiles exist before schedules
EPIC-002 → EPIC-003: Scheduling resolution required for availability/balance behavior
EPIC-003 → EPIC-004: Session governance depends on balance/consumption concepts
EPIC-005 → EPIC-006: Request/case flows require Judge evaluation capabilities
EPIC-010 → EPIC-006: Judge requires household rules as input

Soft Dependencies:
EPIC-008 ⟹ EPIC-005: History/records support request/case auditability
EPIC-009 ⟹ EPIC-008: Child view privacy relies on available record types

External Dependencies:
None identified.
```

**5A.5 — Open Questions / Conflicts Discovered**
```
Logical Conflicts:
None identified.

Missing Information:
- FR-019 placeholder: define content-filter policy for “heavy content filtered at display time” (impacts: EPIC-008, EPIC-009)
- PRD note for EPIC-006/FR-101: clarify level of “reasoning trail” detail exposed to mother (impacts: EPIC-006)

Out-of-Scope Dependencies:
None identified.

Persona / Scope Anomalies:
None identified.
```

**5A.6 — Module Domain Mapping (Optional Hint for MDAP)**
None identified.

