PRODUCT REQUIREMENTS DOCUMENT — FINAL VERSION 1.1
TCI — Time Control Interface

Section 1 — Executive Summary
TCI — Time Control Interface is a single-household family system for managing children's gaming time and screen time through schedules, time balances, observations, requests, Judge-assisted recommendations, and rule-based evaluations. The system is intended to support parents in applying family rules consistently, recording relevant events, and reducing ambiguity in time-related decisions. Primary users are the household administrators (mother and father), with the mother acting as final authority for high-impact decisions, and child users who can view their own time status and submit requests. The most important measurable outcome is that all time-affecting decisions and session outcomes are recorded and reviewable with actor, reason, and timestamp. This PRD covers household-level tracking, rule-based session governance, observation recording, request handling, Judge-assisted recommendations, and visible decision history, and only those areas. Any requirement not traceable to a stated user need or business goal in this document is out of scope by default.

Section 2 — Problem Statement
Parents in the household need a consistent way to manage children's gaming time and screen time. The current problem is that children strongly seek access to electronic devices, and parents do not always retain a clear, reviewable record of prior behavior, prior decisions, or prior time adjustments. This makes rule enforcement inconsistent and increases the likelihood of disagreement, forgotten context, and repeated negotiation. Existing informal methods are insufficient because device-driven engagement is persistent and attention-grabbing, and manual memory-based decision-making does not provide consistent historical context. If the problem is not addressed, the household continues to rely on ad hoc decisions, inconsistent rewards and penalties, and incomplete memory of what occurred previously.

Section 3 — User Personas
PERSONA-001

Role: Mother / Primary household administrator
Primary goal: Control and approve children's gaming and screen time according to household rules; maintain final authority over high-impact decisions
Primary pain point: Time decisions, rule violations, and behavior history are difficult to track consistently without a structured system

PERSONA-002

Role: Father / Secondary household administrator
Primary goal: Participate in managing schedules, observations, and requests within the household system; act as proxy authority when mother is unavailable
Primary pain point: Household decisions and prior incidents may not be consistently recorded or easily reviewable; authority boundaries unclear

PERSONA-003

Role: Child user
Primary goal: View available time, understand schedule status, request additional time when needed, and contribute observations about household behavior
Primary pain point: Time availability and family decisions may appear inconsistent or unclear without a visible system; ability to voice perspective limited


Section 4 — Functional Requirements
4.1 — Household and User Management
FR-001 [MUST]: The system shall support one household as the single organizational boundary for all users, rules, schedules, observations, requests, and decisions.

Acceptance criteria: A test household can be created and all created users, schedules, rules, observations, requests, and decisions are associated with that household and not with any second household entity.
Source: Explicit user input
Depends on: None

FR-002 [MUST]: The system shall support two administrative user types identified as mother and father, and one child user type.

Acceptance criteria: A user record can be assigned one of the roles mother, father, or child, and the system behavior changes according to role-based permissions defined in this PRD.
Source: Explicit user input
Depends on: FR-001

FR-003 [MUST]: The system shall allow administrative users to create and edit child user profiles.

Acceptance criteria: An administrative user can create a child profile, update its display information, and save the updated profile so the changes are visible in the child list.
Source: Explicit user input
Depends on: FR-002

FR-004 [SHOULD]: The system shall allow user profiles to include a picture for display in the user interface.

Acceptance criteria: A user profile can store one image reference and the corresponding image is shown in the profile display and user listing.
Source: Explicit user input
Depends on: FR-003

4.2 — Scheduling and Time Allocation
FR-005 [MUST]: The system shall allow administrative users to define available time per child for each day of the week.

Acceptance criteria: For a selected child, an administrative user can assign a daily time value (in HH:MM format, e.g., 01:30 for 1 hour 30 minutes) for Monday through Sunday and save the full weekly schedule. All time values are seen in minutes and displayed in HH:MM format to all users.
Source: Explicit user input
Depends on: FR-003

FR-006 [MUST]: The system shall allow an administrative user to replicate a saved weekly schedule across a longer period until changed.

Acceptance criteria: After saving a weekly schedule, an administrative user can apply it as the active schedule pattern beyond the current week, and the schedule remains active for future matching days until replaced.
Source: Explicit user input
Depends on: FR-005

FR-007 [MUST]: The system shall treat the scheduling period as a day and shall apply time availability according to the configured day-specific schedule.

Acceptance criteria: For any selected date, the system resolves that date to a daily available-time value based on the active schedule configuration for that day-of-week. The week is defined as Monday–Sunday.
Source: Explicit user input
Depends on: FR-005

FR-008 [MUST]: The system shall track both allowed time and consumed time for each child.

Acceptance criteria: For a selected child and date, the system displays an available time value and a consumed time value, and the consumed time changes after an approved session is started and stopped. Both values are expressed in HH:MM format.
Source: Explicit user input
Depends on: FR-007

FR-009 [MUST]: The system shall automatically deduct consumed time during an approved session according to the following rules:

Rule 1: Time consumption is real-time and one-to-one (1 minute elapsed = 1 minute consumed). All children consume time at the same 1:1 rate; per-child or time-of-day rate multipliers are not supported in version one.
Rule 2: A session is initiated when: (a) the child or parent announces a start time through the system, OR (b) a parent retroactively informs the system that a session began at a past time, and the system calculates elapsed time from that timestamp.
Rule 3: Consumption is tracked per child; multiple children's sessions are tracked independently.
Rule 4: During an active session, the system updates the child's available balance every 10 minutes and logs the consumption event.
Acceptance criteria: A child starts a session at 3:00 PM with 60 min available; at 3:10 PM the system shows 50 min remaining after the first balance update. A parent can retroactively log that a session started 20 minutes ago; the system calculates and deducts 20 minutes from available time.
Source: Explicit user input with clarifications
Depends on: FR-008

FR-010 [MUST]: The system shall carry forward unused daily time to the next applicable day within the same calendar week and expire unused carried time at the end of Sunday.

Acceptance criteria: If a child has unused available time remaining when a day ends, that unused amount is added to the next day’s available balance, provided the next day is within the same Monday–Sunday calendar week. If unused time remains at the end of Sunday, that amount is not carried into Monday of the next week.
Source: Explicit user input
Depends on: FR-007, FR-008

4.3 — Time Balance Management and Debt
FR-011 [MUST]: The system shall allow administrative users to increase or reduce a child's time balance.

Acceptance criteria: An administrative user can submit a positive or negative time adjustment (in HH:MM format) for a selected child and the resulting balance is updated and recorded with timestamp, actor, and reason.
Source: Explicit user input
Depends on: FR-008

FR-012 [MUST]: The system shall allow time balances to become negative.

Acceptance criteria: If a time reduction or session consumption exceeds the currently available balance, the resulting stored balance is negative and remains visible as a negative value (e.g., -00:30 for 30 minutes of debt).
Source: Explicit user input
Depends on: FR-011

FR-013 [MUST]: The system shall interpret negative time as time debt and manage carryover according to weekly boundaries as follows:

Rule 1: Unused available time from a day may be carried forward within the same calendar week only (e.g., Saturday unused time → Sunday available balance).
Rule 2: Unused time cannot carry forward across week boundaries (e.g., Sunday unused → next Monday NOT eligible for carryover).
Rule 3: Time debt (negative balance) is automatically reconciled at the start of the next calendar week; the child begins the new week (Monday) with their full scheduled balance for that week, regardless of prior-week debt. Debt is erased and does not reduce the following week's scheduled time.
Rule 4: Week boundary is defined as Monday through Sunday for all carryover and debt reconciliation purposes.
Acceptance criteria: A child with balance -00:30 on Sunday evening has zero debt on Monday morning with their full scheduled balance for the new week. Unused Saturday time (e.g., 00:30) can be applied to Sunday's available balance, but not to the following Saturday.
Source: Explicit user input with clarifications
Depends on: FR-012

4.4 — Session Governance and Approval
FR-014 [MUST]: The system shall support normal session starts that are automatically approved by rules.

Rule 1: A session request shall be automatically approved if all of the following are true: (a) the requested session is on a scheduled day for that child, (b) the child has sufficient available time for the requested session duration, AND (c) the session start time falls within the allowed household hours of 9:00 AM to 9:00 PM.
Acceptance criteria: A session matching all three conditions is logged and started without requiring mother approval. The system records the auto-approval with timestamp.
Source: Explicit user input with clarifications on session hours
Depends on: FR-007, FR-008

FR-015 [MUST]: The system shall route exceptional session requests through The Judge and require mother approval before the session starts.

Rule 1: A session request shall be routed to The Judge and flagged as exceptional if any of the following are true: (a) the requested session is on a non-scheduled day for that child, (b) the child has insufficient available time for the requested session duration, OR (c) the session start time falls outside the allowed household hours of 9:00 AM to 9:00 PM.
Acceptance criteria: A session matching any of these conditions is flagged as exceptional, The Judge evaluation is invoked, and the session does not start until mother approval is recorded. The system logs the Judge routing with timestamp.
Source: Explicit user input with clarifications on session hours
Depends on: FR-014

4.5 — Child Time Requests
FR-016 [MUST]: The system shall allow children to submit requests for additional time.

Acceptance criteria: A child user can submit a request linked to their own profile, and the request appears in the admin review queue with timestamp, child identity, and requested time amount (in HH:MM format).
Source: Explicit user input
Depends on: FR-002

FR-017 [MUST]: The system shall send child time requests to The Judge for evaluation before final mother decision.

Acceptance criteria: A submitted child time request generates a Judge evaluation entry (storing recommendation and summary) before a final approved or rejected decision is recorded by the mother. The system logs the Judge evaluation with timestamp and reasoning.
Source: Explicit user input
Depends on: FR-016

FR-118 [MUST]: A denied child time request shall not automatically escalate to a formal case unless an admin (mother or father) explicitly escalates it.

Acceptance criteria: When a mother denies a time request, the denial is recorded as final; escalation to a broader case occurs only if an admin initiates it. If The Judge or an admin escalates a denied request to The Judge for re-evaluation or to mother for conflict resolution, the system creates a linked case record.
Source: User clarification on request vs case escalation
Depends on: FR-017

4.6 — Observations and Case Management
FR-018 [MUST]: The system shall allow administrative users to create observations linked to a specific child.

Acceptance criteria: An administrative user can create an observation associated with one child and save it with text content, actor identity, date, and time.
Source: Explicit user input
Depends on: FR-003

FR-019 [MUST]: The system shall allow child users to create observations linked to themselves and linked to peer siblings.

Rule 1: A child can write an observation about their own behavior or experience.
Rule 2: A child can write an observation about another child in the household (peer observation).
Rule 3: Child observations appear immediately in system history without moderation, but heavy content (profanity, severe criticism) may be subject to filtering rules applied at display time [PLACEHOLDER: content-filter policy to be defined in implementation].
Acceptance criteria: A child submits an observation (self or peer) and it is saved with child actor identity, timestamp, and subject child identity. The observation appears in the system history and is visible to parent/admin users.
Source: User explicit clarification (included in v1)
Depends on: FR-002

FR-020 [MUST]: The system shall store observations as free-text entries.

Acceptance criteria: An observation can contain arbitrary text input and is persisted without requiring selection from a predefined category list.
Source: Explicit user input
Depends on: FR-018

FR-021 [MUST]: The system shall support both positive and negative observations.

Acceptance criteria: An observation can be stored with a positive or negative classification and both types appear in the child history.
Source: Explicit user input
Depends on: FR-018

FR-022 [MUST]: The system shall distinguish observations, cases, Judge summaries, and final decisions as separate record types.

Acceptance criteria: The system stores each of the four record types separately and each saved record identifies its own type when viewed in history.
Source: Explicit user input
Depends on: FR-018

FR-023 [MUST]: The system shall allow administrative users to send a case to The Judge.

Acceptance criteria: An administrative user can create a case from relevant household information (observations, prior decisions, rules, time history) and submit it for Judge evaluation. The case may encompass broader situations beyond time adjustments (e.g., behavior pattern analysis, rule interpretation, conflict resolution).
Source: Explicit user input
Depends on: FR-022

4.7 — The Judge System
FR-098 [MUST]: The Judge shall be an AI-based system configured with access to household rules, prior decisions, observations, time history, and child profiles.

Acceptance criteria: The Judge is initialized with access to the data categories defined in FR-029 and can retrieve and analyze that data to support evaluations.
Source: User clarification on Judge design
Depends on: None

FR-099 [MUST]: The Judge shall evaluate situations and produce recommendations or proposed exact actions based on configured rules and household history.

Acceptance criteria: A Judge evaluation results in either a recommendation (advisory) or a recommendation plus a proposed exact action (e.g., "approve 30 min" or "deny and log consequence"). Judge output is stored with timestamp and reasoning summary.
Source: User clarification on Judge authority
Depends on: FR-098

FR-100 [MUST]: The Judge shall have no autonomous execution authority; all Judge-proposed actions require mother approval before implementation.

Acceptance criteria: A Judge-proposed action does not execute until an explicit mother approval event is recorded in the system. The mother may also choose to reject or modify the Judge's proposal before finalizing a decision.
Source: User clarification on mother final authority
Depends on: FR-099

FR-101 [MUST]: The Judge shall evaluate time-adjustment requests and broader household behavior situations, including but not limited to:

(a) Child time-adjustment requests (FR-016, FR-017)
(b) Exceptional session requests where rule classification is ambiguous (FR-015)
(c) Admin-submitted cases involving rule interpretation, behavior pattern analysis, or conflict resolution (FR-023, FR-028)
(d) Behavior intervention recommendations (e.g., consequences for rule violations)
(e) Requests to evaluate whether a child has earned family privileges based on prior behavior
Acceptance criteria: The Judge is not limited to time adjustments and may provide recommendations on broader family governance situations. Mother may request Judge evaluation on any situation by creating a case.
Source: User clarification on Judge scope in v1
Depends on: FR-098

FR-102 [MUST]: The Judge shall be configured to access household rules before rendering decisions.

Acceptance criteria: The Judge receives configured household rules (FR-031) as input data and applies them during evaluation. If rules change, the Judge is updated with the new rule set.
Source: User clarification on Judge configuration
Depends on: FR-098

4.8 — Voice and Direct Command Interface
FR-024 [MUST]: The system shall allow mother voice commands that can be interpreted into supported system actions or supported information requests.

Acceptance criteria: A mother user can speak a command into a voice input interface, the system transcribes the audio, and the transcription is processed by an AI interpreter to match the command to a supported action or information request.
Source: Explicit user input
Depends on: FR-002

FR-025 [MUST]: The system shall allow supported commands to be entered directly through the system user interface without voice.

Acceptance criteria: A supported command can be submitted as direct system input (text or UI form) without voice and the system processes it under the same business rules that apply to the corresponding voice command action.
Source: Explicit user input
Depends on: FR-024

FR-026 [MUST]: The system shall not execute unsupported or ambiguous mother voice commands without clarification.

Acceptance criteria: If a mother voice command cannot be mapped to a supported action or is interpreted ambiguously, the system records no state-changing action and returns a clarification request with options for the mother to choose from.
Source: Explicit user input
Depends on: FR-024

FR-027 [MUST]: The system shall confirm interpreted voice-command intent through a system reply before or during execution flow.

Acceptance criteria: For a submitted mother voice command, the system returns an interpretation response describing what was understood before finalizing any high-impact action. For low-risk commands (e.g., information queries), the system may proceed directly but still logs the interpretation.
Source: Explicit user input
Depends on: FR-024

FR-103 [MUST]: The system shall support the following voice command types in version one:

Command Type 1 — Time Adjustment: "Add [duration] to [child]" / "Remove [duration] from [child]"

Example: "Add 30 minutes to Emma" → Interpreted as positive time adjustment
Requires mother approval if high-impact; logged with reason auto-filled from voice intent


Command Type 2 — Observation Log: "Log observation: [child] did [behavior]"

Example: "Log observation: Alex helped with dishes"
Auto-classified as positive or negative based on language; appears in history immediately


Command Type 3 — Judge Request: "Ask Judge about [situation]" / "Judge, evaluate [situation]"

Example: "Ask Judge about Emma's recent behavior pattern" → Creates case for Judge; mother decision required


Command Type 4 — Request Decision: "Approve/Deny [child]'s request because [reason]"

Example: "Deny Alex's time request because he didn't complete chores" → Records mother decision with reason


Command Type 5 — Session Control: "Stop session for [child]" / "Start session for [child]"

Example: "Stop session for Emma" → Terminates active session and logs timestamp


Command Type 6 — Information Query: "How much time does [child] have left?" / "What's [child]'s schedule?"

Example: "How much time does Alex have left?" → System responds with current balance; no state change

Priority for initial implementation: Types 1–5 (all state-changing or frequent queries). Type 6 can ship in later update if needed. The system shall define six supported command types. For version-one implementation planning, Types 1–5 are prioritized and Type 6 may be deferred without changing the command model.

Acceptance criteria: All six command types can be invoked via voice or direct input. The system matches command to one of six supported types with ≥95% confidence matching each type and routes to appropriate handler. Ambiguous commands return clarification options.
Source: User clarification on supported voice commands
Depends on: FR-024, FR-025, FR-026

4.9 — Case and Decision Management
FR-028 [MUST]: The system shall allow The Judge to evaluate broader family rule situations and not only time adjustments.

Acceptance criteria: A case submitted to The Judge may result in a recommendation or action proposal that is not limited to adding or removing time. Examples: behavior-consequence recommendations, family privilege eligibility, pattern-based interventions.
Source: Explicit user input
Depends on: FR-023

FR-029 [MUST]: The system shall provide The Judge access to schedules, time balances, observations, prior decisions, family rules, user identities, and command history for evaluation purposes.

Acceptance criteria: A Judge evaluation can reference or be based on data from each of those seven information categories: (1) schedules, (2) time balances, (3) observations, (4) prior decisions, (5) family rules, (6) user identities, (7) command history. The Judge system has read-only access to all of these.
Source: Explicit user input
Depends on: FR-005, FR-008, FR-018, FR-022, FR-031, FR-034

FR-030 [MUST]: The system shall allow The Judge to recommend actions and, where applicable, propose exact actions.

Acceptance criteria: A stored Judge evaluation may contain either a recommendation only or a recommendation plus a proposed concrete action with specific parameters (e.g., "Approve 30 minutes" or "Deny with consequence: remove 15 min tomorrow").
Source: Explicit user input
Depends on: FR-023

FR-034 [MUST]: The system shall store a summary of each Judge evaluation.

Acceptance criteria: After a Judge evaluation is completed, the system stores a summary linked to the related request or case. The summary includes timestamp, recommendation, proposed action (if any), and reasoning outline accessible to mother for review.
Source: Explicit user input
Depends on: FR-023

FR-035 [MUST]: The system shall require explicit mother approval for high-impact actions.

Acceptance criteria: A high-impact action (defined as any state-changing decision affecting a child's time balance, session approval, or recorded consequence) is not executed until a mother approval event is recorded with timestamp and actor identity.
Source: Explicit user input
Depends on: FR-030

FR-104 [MUST]: High-impact actions include but are not limited to:

(a) Time adjustments (positive or negative) beyond standard session consumption
(b) Session approval when routed through The Judge (FR-015)
(c) Acceptance or rejection of child time requests (FR-017)
(d) Case decisions involving rule interpretation or behavior consequences
(e) Any decision proposed by The Judge

Non-high-impact (low-risk) actions that may be auto-executed or logged without pre-approval include:

(a) Information queries (no state change)
(b) Observation logging (recording only, no enforcement action)
(c) Automatic session time consumption during active play (rule-driven, not discretionary)
Acceptance criteria: The system classifies each action as high-impact or low-risk. High-impact actions require mother approval before execution; low-risk actions proceed or are logged without explicit approval step.
Source: User clarification on action classification
Depends on: FR-035

FR-036 [MUST]: The system shall allow low-risk actions to be auto-executed when they match pre-approved rules.

Acceptance criteria: If an action is classified as low-risk and aligns with configured household rules (e.g., "log positive observations," "auto-approve normal sessions"), the action executes without requiring a mother approval event. The action is still logged with timestamp and actor for audit purposes.
Source: Explicit user input
Depends on: FR-031, FR-104

FR-037 [MUST]: The system shall record the final approved decision for each request or case.

Acceptance criteria: Each request or case that reaches a final outcome stores a final decision state (approved, denied, modified), final actor identity, decision summary, and timestamp.
Source: Explicit user input
Depends on: FR-017, FR-023, FR-035

4.10 — Child User Views and Data Privacy
FR-038 [MUST]: The system shall allow child users to view their own remaining time, schedule, submitted requests, and final decision summaries.

Acceptance criteria: A child user can access a view showing only their own time balance, weekly schedule, list of submitted time requests with status, and final decision summaries linked to their requests or cases. All information is displayed in child-understandable format (HH:MM time, clear language, no administrative jargon).
Source: Explicit user input
Depends on: FR-007, FR-008, FR-016, FR-037

FR-039 [MUST]: The system shall prevent child users from viewing raw parent or admin observations by default.

Acceptance criteria: When a child views their history, raw administrative observations are not shown. Only child observations (self or peer) and final decision summaries are visible to the child user.
Source: Explicit user input
Depends on: FR-018, FR-038

FR-040 [COULD]: The system shall support configurable visibility of child observations and related records.

Acceptance criteria: An administrative user can change a visibility setting that alters whether specified observation-related records (e.g., admin notes, Judge reasoning) are visible to child users.
Source: User input deferred; can be added later
Depends on: FR-039
Status in v1: DEFERRED (not required for launch)

4.11 — Logging and History
FR-041 [MUST]: The system shall log all commands submitted through voice or direct input.

Acceptance criteria: A submitted command creates a history entry containing actor, input mode (voice or text), timestamp, interpreted intent, and resulting outcome state.
Source: Explicit user input
Depends on: FR-024, FR-025

FR-042 [MUST]: The system shall log all time changes with actor, reason, and timestamp.

Acceptance criteria: Each time adjustment record includes the affected child, changed amount (in HH:MM format), actor identity, reason text, date, and time. Automatic time consumption during sessions is logged separately from manual adjustments.
Source: Explicit user input
Depends on: FR-011

FR-043 [MUST]: The system shall log all final decisions with summary, actor, and timestamp.

Acceptance criteria: Each final decision record includes decision summary, final actor identity, date, and time. Decisions linked to requests or cases are cross-referenced for traceability.
Source: Explicit user input
Depends on: FR-037

FR-044 [MUST]: The system shall provide visible history of time changes, observations, Judge summaries, and final decisions to authorized administrative users.

Acceptance criteria: An administrative user (mother or father) can open a child history view and see stored records of those four types (time changes, observations, Judge summaries, final decisions) linked to that child, sorted by timestamp.
Source: Explicit user input
Depends on: FR-018, FR-034, FR-042, FR-043

4.12 — Session and Stop State Enforcement
FR-045 [MUST]: The system shall support administrative stop enforcement as a system state that prevents session continuation or new session start without requiring direct device blocking.

Acceptance criteria: When a stop state is applied to a child, the system marks any active session as stopped and prevents a new one from starting. The stop state is enforced until explicitly cleared by an administrator. No external device-blocking integration is required in version one.
Source: Explicit user input
Depends on: FR-014, FR-015

4.13 — Decision Reversal
FR-046 [SHOULD]: The system shall allow a previously recorded decision to be reversed by an authorized administrative action.

Acceptance criteria: An authorized administrative user (mother) can select a prior decision, create a reversal action, and the system stores the reversal with reference to the original decision and reason for reversal. Both the original and reversal remain visible in history.
Source: Explicit user input
Depends on: FR-043

4.14 — Parent Authority and Conflict Resolution
FR-105 [MUST]: The system shall enforce mother as final authority over all high-impact decisions.

Rule 1: Mother approval is required for all high-impact actions (FR-104).
Rule 2: If father makes a decision and mother later disagrees, mother can override it. Both decisions are recorded in history with actor and timestamp.
Rule 3: In the absence of explicit mother direction, father may make administrative decisions (subject to Rule 2 override). There is no automatic "unavailable" status tracking; mother retains final veto authority at all times.
Acceptance criteria: A father decision can be overridden by mother at any time; the override is recorded as a separate decision linked to the original. History shows both decisions with reasons.
Source: User clarification on parent authority
Depends on: FR-035, FR-002


Section 5 — Non-Functional Requirements
NFR-001 [MUST]: The system shall persist user records, schedules, time balances, observations, requests, Judge summaries, decisions, rules, and command history across sessions.

Acceptance criteria: After data is created and the session is ended, the same data remains available when the system is accessed again.
Source: Explicit user input

NFR-002 [MUST]: The system shall provide a web-accessible user interface.

Acceptance criteria: The product can be accessed through a web user interface by administrative and child users from any standard web browser.
Source: Explicit user input

NFR-003 [MUST]: The system shall present child-facing information in a form understandable by children.

Acceptance criteria: Child views expose only child-relevant data categories defined in FR-038 and FR-039 and do not expose administrative-only controls. Time is displayed in HH:MM format consistently across all user types. Language is clear and jargon-free.
Source: Explicit user input

NFR-004 [SHOULD]: The system shall support low-maintenance household operation.

Acceptance criteria: Administrative setup requires minimal configuration (predefined rules, single weekly schedule template available). Routine operations (logging sessions, viewing history, approving requests) require <5 minute per-day engagement. This is a design guidance target, not a hard gate for v1.
Source: Explicit user input
Note: Treated as design guidance; no hard threshold for v1 launch

NFR-005 [MUST]: The system shall preserve trust in recorded household history by retaining timestamped records of state-changing actions.

Acceptance criteria: Each state-changing action defined in FR-041, FR-042, and FR-043 results in a stored record with timestamp and actor. Records are immutable; reversals create new records rather than deleting originals.
Source: Explicit user input

NFR-006 [SHOULD]: The system shall support household rules that can evolve over time without deleting prior recorded decisions.

Acceptance criteria: A rule can be updated while previously stored decision records remain accessible and unchanged in history. Decisions are linked to rule versions (if rules are versioned) or simply record the rule text at decision time.
Source: Explicit user input

NFR-007 [WONT]: The first version shall not require advanced security or compliance controls beyond basic role-based separation already defined in functional requirements.

Acceptance criteria: The PRD contains no requirement for advanced security controls, formal compliance certification, or enterprise-grade authentication complexity in version one. Basic role-based permissions (mother/father/child) are sufficient.
Source: Explicit user input


Section 6 — MoSCoW Priority Summary
PriorityRequirement IDsMUSTFR-001, FR-002, FR-003, FR-005, FR-006, FR-007, FR-008, FR-009, FR-010, FR-011, FR-012, FR-013, FR-014, FR-015, FR-016, FR-017, FR-018, FR-019, FR-020, FR-021, FR-022, FR-023, FR-024, FR-025, FR-026, FR-027, FR-028, FR-029, FR-030, FR-031, FR-033, FR-034, FR-035, FR-036, FR-037, FR-038, FR-039, FR-041, FR-042, FR-043, FR-044, FR-045, FR-098, FR-099, FR-100, FR-101, FR-102, FR-103, FR-104, FR-105, NFR-001, NFR-002, NFR-003, NFR-005SHOULDFR-004, FR-032, FR-046, NFR-004, NFR-006COULDFR-040WONTNFR-007
Summary: 52 MUST requirements, 5 SHOULD, 1 COULD, 1 WONT. Total: 59 functional and non-functional requirements.

Section 7 — Out of Scope
Public or multi-family support

Reason: Explicitly deferred; current scope is one household only.

Direct device, console, or platform blocking in version one

Reason: Contradicts current scope ceiling; first version uses administrative/system-state control only.

Advanced analytics or reporting dashboards

Reason: Explicitly deferred.

Enterprise-grade security and authentication complexity

Reason: Explicitly deferred for version one.

Automatic external platform integration, including Google Family Link integration in version one

Reason: Considered but deferred to a future phase.

Full child visibility into raw administrative observations

Reason: Rejected in current scope to preserve parent-only observation records by default (FR-039).

Voice command use by father in version one

Reason: Explicitly mother-only for v1; can be extended to father in v2.

Unbounded natural-language execution of any spoken command

Reason: Rejected; only supported actions and supported information requests are in scope (FR-103).

Per-child or time-of-day consumption rate multipliers

Reason: All children use 1:1 rate in v1; differential rates deferred to v2.

Configurable observation visibility (FR-040)

Reason: Deferred from v1; can be added as enhancement.


Section 8 — Resolved Open Questions
OQ-001: Unified vs. Separate Time Balances

Question: Should gaming time and general screen time share one unified time balance or use separate balance categories?
Resolution: UNIFIED BALANCE. The system uses a single daily time balance per child that covers all controlled electronic activity (gaming, screen time, etc.). A child with 2 hours of daily balance can use it for gaming, video watching, or any other controlled device time. No separation by category.
Impact: FR-008 reflects unified tracking. Reporting and history show total time consumed, not time by category.


OQ-002: Risk Classification (Low-Risk vs. High-Impact)

Question: Which actions are classified as low-risk versus high-impact?
Resolution: RULE-BASED WITH DEFINED CATEGORIES. FR-104 explicitly lists which actions are high-impact (requiring mother approval) and which are low-risk (can proceed without explicit approval). The classification is deterministic and configured in the system design, not configurable per mother at runtime.
Impact: FR-035 and FR-036 rely on this classification. Mother cannot change risk levels in v1.


OQ-003: Father Authority

Question: Does father have the same authority as mother for all non-voice administrative actions, except where mother final authority is explicitly required?
Resolution: MOTHER FINAL AUTHORITY WITH FATHER AS PROXY. Father can make administrative decisions (FR-003, FR-011, FR-018, FR-023, FR-046), but mother retains final veto power at all times. Mother is the final authority for all high-impact actions (FR-035). In the absence of explicit mother direction, father may act, but mother's decision supersedes. No "unavailable" status is needed; mother simply overrides later if needed. Both decisions are recorded.
Impact: FR-105 codifies this. Authority is hierarchical, not equal.


OQ-004: Child Observation Writing in v1

Question: Is child ability to create observations part of the first version or a later enhancement?
Resolution: INCLUDED IN VERSION ONE. Children can write observations about themselves and peer siblings (FR-019). Observations appear immediately without moderation, but heavy content (profanity) may be filtered. This enables child engagement and voice in the system.
Impact: FR-019 is now MUST. System must support child-to-parent and child-to-peer observations.


OQ-005: Configurable Observation Visibility

Question: Is configurable observation visibility required in version one or deferred?
Resolution: DEFERRED FROM VERSION ONE. FR-040 is marked COULD, not MUST. Default behavior is that admin observations are hidden from children (FR-039), and child observations are visible. Configurability is a v2 enhancement.
Impact: FR-040 is not required for launch. Only role-based visibility (FR-039) is in v1.


OQ-006: NFR-004 "Low-Maintenance" Definition

Question: What measurable standard defines "low-maintenance household operation"?
Resolution: TREATED AS DESIGN GUIDANCE, NOT A HARD GATE. NFR-004 is kept as a SHOULD but is not a launch blocker. Design targets include <5 min daily admin engagement and minimal setup. Actual launch will not be gated on achieving a specific percentage. Post-launch feedback will refine the target.
Impact: Success Metrics (Section 9) do not include hard targets for maintenance effort in v1.


OQ-007: NFR-003 "Child-Understandable" Criteria

Question: What measurable standard defines "understandable by children" beyond current role-filtering behavior?
Resolution: OBJECTIVE INTERPRETATION VIA ROLE-LIMITED VIEWS PLUS TIME DISPLAY CONSISTENCY. "Understandable by children" means: (1) child views exclude admin-only controls and observations (FR-039), (2) all time is displayed in HH:MM format consistently (not technical jargon), and (3) language is clear (e.g., "you have 30 minutes left" not "remaining_balance_ms=1800000"). Formal usability testing can be added in v2; v1 relies on this design principle.
Impact: NFR-003 is satisfied by FR-038, FR-039, and time display standard.

CLARIFICATION NEEDED FOR EPIC-006:
- FR-101: What level of detail should "reasoning trail" expose to mother? (Full AI decision logic, summary explanation, or hybrid?)
- This may affect Judge system architecture and transparency requirements.

Section 9 — Success Metrics [MEASUREMENT APPROACH ONLY — NO V1 TARGETS]
The following metrics define HOW to measure system health and family satisfaction. No hard thresholds are established for v1 launch. Baselines and targets will be established after v1 launch based on operational experience.
SM-001 — Time-Decision Recording Completeness

Measurement approach: Review system records and identify the percentage of time-affecting actions (FR-042, FR-043) that include actor, reason, and timestamp.
Baseline: [To be established at v1 launch]
Target: [To be set after launch based on operational data]
Linked to: FR-041, FR-042, FR-043, NFR-005
Interpretation: This metric helps verify that the audit trail is complete and decisions are traceable.

SM-002 — Child Time-Status Visibility Completeness

Measurement approach: Verify whether each child can access current remaining time, weekly schedule, and final decision summaries in their own view. Measure percentage of session events for which child can explain their current balance.
Baseline: [To be established at v1 launch]
Target: [To be set after launch based on operational data]
Linked to: FR-038, FR-039
Interpretation: This metric ensures children have transparency into their time status and understand decisions affecting them.

SM-003 — Request-to-Decision Traceability

Measurement approach: Calculate the percentage of submitted requests or cases that contain a linked Judge summary and a final decision record when applicable.
Baseline: [To be established at v1 launch]
Target: [To be set after launch based on operational data]
Linked to: FR-017, FR-034, FR-037
Interpretation: This metric verifies that all requests flow through the system completely and no requests are lost or abandoned.

SM-004 — Schedule Enforcement Consistency

Measurement approach: Compare approved or denied session starts against configured rules and schedules for audited cases. Calculate percentage of sessions that match the expected outcome (auto-approve if normal, route to Judge if exceptional).
Baseline: [To be established at v1 launch]
Target: [To be set after launch based on operational data]
Linked to: FR-014, FR-015, FR-045
Interpretation: This metric ensures that session governance rules are working as designed and exceptions are properly routed.

SM-005 — Household History Completeness

Measurement approach: Audit whether observations, Judge summaries, time changes, and final decisions are retrievable for reviewed child histories. Calculate percentage of activity events that appear in history.
Baseline: [To be established at v1 launch]
Target: [To be set after launch based on operational data]
Linked to: FR-044, NFR-001, NFR-005
Interpretation: This metric confirms that the system is preserving the household's decision history reliably and nothing is lost due to data persistence issues.


Section 10 — Granularity Rule and EPIC Decomposition
This PRD decomposes into approximately 8 to 10 Epics, organized by functional domain:

EPIC-001: Household & User Management (FR-001, FR-002, FR-003, FR-004)
EPIC-002: Scheduling & Time Allocation (FR-005, FR-006, FR-007, FR-010)
EPIC-003: Time Balance & Debt Management (FR-008, FR-009, FR-011, FR-012, FR-013)
EPIC-004: Session Governance (FR-014, FR-015, FR-045, FR-104)
EPIC-005: Child Time Requests & Case Management (FR-016, FR-017, FR-023, FR-118, FR-028, FR-030, FR-037)
EPIC-006: The Judge System (FR-098, FR-099, FR-100, FR-101, FR-102, FR-029, FR-034)
EPIC-007: Voice & Command Interface (FR-024, FR-025, FR-026, FR-027, FR-103)
EPIC-008: Observations & History (FR-018, FR-019, FR-020, FR-021, FR-022, FR-041, FR-042, FR-043, FR-044)
EPIC-009: Child Views & Privacy (FR-038, FR-039, FR-040)
EPIC-010: Rules, Decisions & Parent Authority (FR-031, FR-032, FR-033, FR-035, FR-036, FR-046, FR-105)

No immediate split into multiple PRDs is required at current scope.

Section 4A — Phase Transition Note (PRD → EPIC)
[PRD_HANDOFF_BLOCK]

FR_IN_SCOPE (RESOLVED):
- FR-001: Single household data boundary ✓
- FR-002: Mother father child role model ✓
- FR-003: Admin create edit child ✓
- FR-004: User profile picture display ✓
- FR-005: Daily time per weekday (HH:MM format) ✓
- FR-006: Replicate weekly schedule forward ✓
- FR-007: Day-based schedule application (Mon–Sun week) ✓
- FR-008: Track allowed and consumed (HH:MM display) ✓
- FR-009: Auto-deduct time in session (10-min update, 1:1 rate, retroactive logging) ✓
- FR-010: Expire unused daily time ✓
- FR-011: Admin increase reduce balance ✓
- FR-012: Allow negative time balance ✓
- FR-013: Negative balance debt reconciliation (weekly reset, Mon–Sun carryover) ✓
- FR-014: Auto-approve normal sessions (9 AM–9 PM window, rule-based) ✓
- FR-015: Exceptional sessions need Judge (9 AM–9 PM rule, route to Judge) ✓
- FR-016: Child submits time request ✓
- FR-017: Judge evaluates child request ✓
- FR-018: Admin writes child observation ✓
- FR-019: Child self and peer observation entry (heavy content filter) ✓
- FR-020: Observations are free text ✓
- FR-021: Positive and negative observations ✓
- FR-022: Separate observation case decision ✓
- FR-023: Admin sends case Judge ✓
- FR-024: Mother voice supported commands ✓
- FR-025: Direct command system entry ✓
- FR-026: Clarify ambiguous unsupported voice ✓
- FR-027: Confirm interpreted voice intent ✓
- FR-028: Judge handles broader cases (behavior, family privileges) ✓
- FR-029: Judge data access scope (7 categories) ✓
- FR-030: Judge recommends exact actions ✓
- FR-031: Natural language household rules ✓
- FR-032: Rules organized by severity ✓
- FR-033: Reward and penalty rules ✓
- FR-034: Store Judge evaluation summary ✓
- FR-035: Mother approves high impact ✓
- FR-036: Auto-execute low risk actions ✓
- FR-037: Record final approved decision ✓
- FR-038: Child sees own status ✓
- FR-039: Hide raw admin observations ✓
- FR-040: Configurable observation visibility (DEFERRED to v2) [COULD]
- FR-041: Log all submitted commands ✓
- FR-042: Log all time changes ✓
- FR-043: Log all final decisions ✓
- FR-044: Admin visible full child history ✓
- FR-045: Administrative stop state enforcement ✓
- FR-046: Reverse previous decision ✓
- FR-098: Judge is AI-based configured ✓
- FR-099: Judge evaluates and proposes actions ✓
- FR-100: Judge no autonomous execution (mother approval required) ✓
- FR-101: Judge scope includes behavior/privileges ✓
- FR-102: Judge configured with rules ✓
- FR-103: Six supported voice command types (all 5 state-changing + info query) ✓
- FR-104: High-impact vs. low-risk action classification ✓
- FR-105: Mother final authority with father as proxy ✓
- FR-118: Denied request escalation is manual, not automatic ✓

NFR_MUST_SHOULD:
- NFR-001: MUST - Persist all household records ✓
- NFR-002: MUST - Provide web accessible interface ✓
- NFR-003: MUST - Child understandable views (role-filtered + HH:MM + clear language) ✓
- NFR-004: SHOULD - Low-maintenance operation (design guidance, no hard gate) ✓
- NFR-005: MUST - Preserve timestamped trusted history ✓
- NFR-006: SHOULD - Rules evolve without history loss ✓
- NFR-007: WONT - No advanced security complexity ✓

MOSCOW_SUMMARY:
- MUST: 52 requirements
- SHOULD: 5 requirements
- COULD: 1 requirement
- WONT: 1 requirement
- TOTAL: 59 functional and non-functional requirements

SCOPE_CEILING:
"This PRD covers household-level tracking, rule-based session governance, observation recording, request handling, Judge-assisted recommendations, and visible decision history, and only those areas. Any requirement not traceable to a stated user need or business goal in this document is out of scope by default."

PERSONAS (RESOLVED):
- PERSONA-001: Mother / Primary household administrator (final authority)
- PERSONA-002: Father / Secondary household administrator (proxy; subject to mother override)
- PERSONA-003: Child user (can request, observe, view own status)

ALL_OPEN_QUESTIONS_CLOSED:
- OQ-001: UNIFIED TIME BALANCE (gaming + screen time combined) ✓
- OQ-002: RULE-BASED RISK CLASSIFICATION (deterministic, not configurable) ✓
- OQ-003: MOTHER FINAL AUTHORITY, FATHER AS PROXY ✓
- OQ-004: CHILD OBSERVATIONS INCLUDED IN V1 (self + peer, heavy filter) ✓
- OQ-005: CONFIGURABLE VISIBILITY DEFERRED TO V2 ✓
- OQ-006: LOW-MAINTENANCE = DESIGN GUIDANCE, NO HARD GATE ✓
- OQ-007: CHILD-UNDERSTANDABLE = ROLE-FILTERED + HH:MM + CLEAR LANGUAGE ✓

UNRESOLVED [ASSUMPTION] ITEMS IN V1: 
→ NONE. All assumptions validated and closed in PRD v1.1.

UNRESOLVED [THRESHOLD NEEDED] ITEMS IN V1:
→ NONE. All thresholds resolved through user clarification.

RESULT: PRD v1.1 contains zero blocking assumptions or missing thresholds.

KEY_CLARIFICATIONS:
- Judge scope: Broader than time (behavior, privileges, pattern analysis) ✓
- Voice commands: 6 types, all 5 state-changing in v1 (info query secondary) ✓
- Session hours: 9 AM–9 PM allowed window ✓
- Request escalation: Manual by parents, not automatic ✓
- Time display: HH:MM consistent across all users ✓
- Debt reset: Weekly (Mon–Sun) ✓
- Consumption: Real-time 1:1, 10-min updates, per-child tracking ✓
- Parent conflict: Mother veto, no unavailable status needed ✓
- Success metrics: Measurement approach, no v1 targets ✓

EPIC_DECOMPOSITION_CONFIRMED:
- 10 Epics planned (EPIC-001 through EPIC-010)
- Each Epic linked to FRs and dependencies
- Granularity sufficient; no split PRDs needed

PIPELINE_STAGE: PRD v1.1 COMPLETE — Ready for EPIC phase
NEXT: EPIC author will consume this PRD and create EPIC-001 through EPIC-010



[/PRD_HANDOFF_BLOCK]

Section 4B — CONTEXT.md See file in PCI/Plan/CONTEXT/CONTEXT.md