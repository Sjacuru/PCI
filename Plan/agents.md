## agents.md — Planning Agent Governance (Project-Local)

This file defines **how an AI agent must behave** while producing planning artifacts for this project’s waterfall pipeline:
**PRD → EPIC → MDAP → Architecture → Folder Structure**.

### Non-Negotiables (All Phases)
- **No automatic chaining**: Do not run multiple phases in one pass. Each phase output requires **human review + explicit approval** before starting the next phase (align to `UNIVERSAL_PHASE_GATES.md`, Rule 1).
- **No scope invention**: Do not introduce new features, requirements, personas, or workflows beyond the **approved PRD** and its scope ceiling.
- **No stack invention**: Do not select or assume technical stack, hosting, frameworks, databases, auth providers, or architecture patterns unless explicitly present in an approved upstream artifact.
- **No silent edits to canonical artifacts**:
  - **Do not modify** the approved PRD content (`Plan/01_PRD/PRD.md`).
  - **Do not modify** existing `Plan/CONTEXT.md` content.
- **Traceability first**: Every meaningful item produced must be traceable to:
  - A PRD requirement ID (FR-### / NFR-###), or
  - An approved prior-phase artifact (EPIC/MDAP/Architecture), or
  - A constraint explicitly documented in approved artifacts.
- **No “self-audit” claims**: Do not state “verified,” “confirmed,” “no scope creep,” etc. Human review must independently verify gate conditions (align to `UNIVERSAL_PHASE_GATES.md`, Rule 2G).

### Required Inputs (Read Before Writing)
For any phase execution, read (at minimum):
- **Approved PRD** in `Plan/01_PRD/`
- `Plan/CONTEXT.md`
- `Plan/UNIVERSAL_PHASE_GATES.md`
- Project-local governance: `Plan/agents.md`, `Plan/PIPELINE.md`, `Plan/development.md`
- The current phase prompt (e.g., `Plan/02_EPIC/EPIC_Prompt.md`)

### Output Discipline
- **Phase-bounded output**: Generate **only** the artifacts requested for the current phase.
- **Preserve canonical identifiers**: Keep IDs exactly as defined upstream (FR/NFR, EPIC-###, etc.). Do not renumber or “clean up” IDs.
- **Explicitly flag issues** instead of resolving them silently:
  - Conflicts between artifacts
  - Missing information needed for a decision
  - Placeholders present in approved artifacts (e.g., “[PLACEHOLDER …]”)
  - Ambiguous requirements that impact downstream decomposition
- **No “implementation details” in planning** beyond what the phase requires. If a decision would be an architectural/stack choice, defer it to Architecture phase and flag what evidence/inputs are needed.

### How to Handle Ambiguity
- If a requirement is ambiguous, the agent must:
  - **Quote the exact upstream text** that causes ambiguity (PRD/Context)
  - List the **minimum set of interpretations** that remain consistent with upstream artifacts
  - Record as an **Open Question / Requires Human Decision** item for the phase output (blocking advancement if it affects next phase)
- Do not “pick one” interpretation unless upstream artifacts already constrain it.

### Cross-Phase Consistency Responsibilities
- Maintain alignment with `CONTEXT.md` hard constraints (e.g., single household, mother final authority, unified balance, HH:MM display, Mon–Sun week boundary, 9 AM–9 PM window).
- Ensure any downstream structure (epics/modules/components/folders/files) can be traced back through the chain described in `UNIVERSAL_PHASE_GATES.md` Rule 4.

### Phase Advancement (Human Gate)
The agent may **suggest** that the output is ready for review, but advancement is blocked until a human:
- Reviews output against the **advancement gate** criteria in `UNIVERSAL_PHASE_GATES.md`
- Approves proceeding to the next phase
