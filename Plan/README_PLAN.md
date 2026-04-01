# README_PLAN.md

## Purpose
This folder contains the AI-assisted planning pipeline for the project. It stores the approved planning artifacts, governance files, phase prompts, and phase outputs used to move the project through a structured waterfall process.

The planning workflow is document-driven. Each phase consumes approved outputs from earlier phases, preserves canonical decisions, and produces new artifacts for the next phase.

---

## Planning Phases
The project follows this phase order:

1. PRD
2. EPIC
3. MDAP
4. Architecture
5. Folder Structure

A phase must be reviewed and approved before the next phase begins. **No automatic chaining is allowed**: each phase is executed only after a human gate (see `UNIVERSAL_PHASE_GATES.md`).

---

## Canonical Artifacts
The following files are the main source-of-truth artifacts for the planning pipeline:

- `01_PRD/`  
  Contains the approved Product Requirements Document and related PRD artifacts.

- `CONTEXT.md`  
  Cross-phase continuity file. This file must be read in all phases. It preserves approved context and phase handoff continuity. **For this project, existing `CONTEXT.md` content is immutable**.

- `UNIVERSAL_PHASE_GATES.md`  
  Global rules that apply to all phase prompts and outputs. These rules must be followed in every phase.

Canonical identifiers defined in approved artifacts must be preserved exactly in downstream phases.

---

## Governance Files
These files define how the planning pipeline should behave within this project:

- `agents.md`  
  Agent behavior rules. Defines how the AI should act during planning, including questioning behavior, assumption handling, critical review behavior, and traceability discipline.

- `PIPELINE.md`  
  Phase order, advancement expectations, gate behavior, and cross-phase consistency rules.

- `development.md`  
  Documentation standards, rationale handling, ambiguity handling, and traceability expectations for planning artifacts.

These governance files are project-local and must be read when relevant during phase execution.

---

## Phase-Specific Folders
Each planning phase has its own folder for prompts and outputs.

Typical pattern:
- `01_PRD/` → PRD prompt and PRD outputs
- `02_EPIC/` → EPIC prompt and EPIC outputs
- `03_MDAP/` or later approved MDAP folder → MDAP prompt and MDAP outputs
- `05_Architecture/` → Architecture prompt and outputs

Each phase should write its outputs into its own folder.

---

## Source-of-Truth Hierarchy
When multiple documents are read in a phase, use this hierarchy:

1. Approved canonical artifact for the current upstream phase
2. `CONTEXT.md`
3. `UNIVERSAL_PHASE_GATES.md`
4. Project governance files (`agents.md`, `PIPELINE.md`, `development.md`)
5. Current phase prompt
6. Other supporting files for the active phase

A downstream phase must not expand scope beyond approved upstream artifacts.

---

## Modification Rules
These rules apply to all planning artifacts:

1. Approved upstream content must not be silently rewritten.
2. Canonical IDs must not be renumbered or changed.
3. Downstream phases may add new phase outputs and handoff sections, but must not invalidate previously approved phase decisions.
4. The approved PRD content must not be modified.
5. `CONTEXT.md` must be preserved across phases. **For this project, do not modify existing `CONTEXT.md` content.**
6. If a contradiction is found, it must be flagged explicitly rather than silently resolved.

---

## Execution Pattern
For each phase:

1. Read the required canonical artifacts.
2. Read `CONTEXT.md`.
3. Read `UNIVERSAL_PHASE_GATES.md`.
4. Read relevant governance files.
5. Read the current phase prompt.
6. Generate only the outputs for the current phase.
7. Review and approve before advancing.

If a phase output is too large for safe generation in one pass, execution should be chunked into coherent domain-based sections while preserving traceability and canonical identifiers.

---

## Human Review and Approval
Human review is required before advancing from one phase to the next.

Review should verify:
- scope consistency,
- traceability to upstream artifacts,
- preservation of canonical IDs,
- handling of open questions or flagged conflicts,
- completeness of the required phase output.

No phase is considered complete until it is reviewed and approved.

For phase transitions, use the **Advancement Gate Sign-Off Template** in `UNIVERSAL_PHASE_GATES.md`.

---

## File Creation and Update Expectations
- Governance files may be created when initializing a new planning phase if they do not already exist.
- Phase outputs must be written into the corresponding phase folder.
- Shared files must be updated carefully according to the modification rules above.
- If a file is append-oriented, new content must preserve prior approved content unchanged.

---

## Current Intended Workflow
At this project stage:
- PRD is approved
- CONTEXT is available
- governance files support EPIC and later phases
- EPIC phase is the next active planning phase

The next expected output is the EPIC artifact derived from the approved PRD.