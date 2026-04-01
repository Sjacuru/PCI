## Folder/File Structure — Readiness & Convention Lock (Pre-Folder Output)

### Canonical Inputs (Read-Only)
- **PRD**: `Plan/01_PRD/PRD.md`
- **EPIC**: `Plan/02_EPIC/EPIC.md`
- **MDAP (canonical registry + module relationships)**: `Plan/03_MDAP/MDAP.md`
- **MDAP validation**: `Plan/03_MDAP/06_MDAP_DEPENDENCIES.md`, `Plan/03_MDAP/07_MDAP_COVERAGE_AUDIT.md`
- **Architecture**: `Plan/04_Architecture/Architecture.md`
- **Hard constraints**: `Plan/CONTEXT.md`
- **Governance**: `Plan/UNIVERSAL_PHASE_GATES.md`, `Plan/agents.md`, `Plan/PIPELINE.md`, `Plan/development.md`, `Plan/README_PLAN.md`
- **Folder-structure prompt**: `Plan/05_FolderSutructure/Folder_Prompt.md`

### Scope Boundary (This Document)
- This output is **not** the folder/file structure.
- This output assesses **readiness** to generate a deterministic structure and locks the **minimum conventions** required to do so safely (without inventing stack or scope).

---

## 1) Architecture Information Sufficiency (Determinism Assessment)
### What Architecture provides (usable for deterministic structure)
- **System style**: modular monolith with strict internal component boundaries.
- **Component list + module mapping**: components C-01..C-11 mapped to specific MDAP module IDs.
- **Dependency direction** (component-level) derived from MDAP dependency reconciliation.
- **Explicit exclusions**: no tech stack, no deployment topology, no folder/file structure yet.

### What Architecture does NOT provide (blocks deterministic file-level generation)
The folder prompt expects “Technology stack (languages, frameworks, databases)” and file-level conventions; the approved architecture deliberately does not select them. This creates non-determinism for:
- **Source root** naming (`src/` vs `app/` vs `packages/`), and whether structure is single-app vs multi-package.
- **File extensions** and module boundary idioms (e.g., `.ts`/`.tsx` vs `.py` vs `.cs`).
- **Test layout conventions** (test framework expectations; file suffixes; mirror rules).
- **How “Interface” vs “Domain Logic” vs “Integration” module types map to directories**.
- **Config/env file expectations** (the prompt demands a config/secrets table; without stack/runtime, the list is not deterministic).

Conclusion (for human gate): the architecture provides **component boundaries** and **module mapping**, but does **not** provide enough **technology and file-convention** detail to deterministically generate the actual folder tree in a single, safe pass.

---

## 2) Component + Module Availability & Mappability
### MDAP module registry availability
- `Plan/03_MDAP/MDAP.md` contains an append-only `[CONTEXT.MD_UPDATE]` block with the **MDAP Module Registry** listing **38 modules** (`MODULE-001-01` .. `MODULE-010-04`) including module type and domain.
- `Plan/03_MDAP/06_MDAP_DEPENDENCIES.md` provides additional module-to-module dependency details beyond the consolidated list in `MDAP.md`.

### Architecture component mapping availability
- `Plan/04_Architecture/Architecture.md` enumerates components **C-01..C-11** and maps each to specific module IDs.

### Notable input gap to flag (does not erase mappability, but reduces determinism)
- `06_MDAP_DEPENDENCIES.md` and `07_MDAP_COVERAGE_AUDIT.md` reference `Plan/03_MDAP/02_MDAP_CHUNK_A_CORE.md`; that file is not present in the workspace. The registry in `MDAP.md` still includes the Chunk A modules (MODULE-001-01..MODULE-003-03), so module IDs remain available for mapping.

Conclusion: MDAP modules and architecture components are **available and mappable** at the identifier level (component ↔ module), but file-level mapping rules still need conventions and stack decisions (see next sections).

---

## 3) Missing Decisions Required for Folder/File Structure Generation
These are **structure-enabling conventions** (not implementation logic) that must be decided explicitly to avoid inventing files/folders.

### 3.1 Stack & language conventions (required by folder prompt)
- **Primary language/runtime** (drives file extensions and entry points).
- **Frontend presence and language** (NFR-002 requires web UI; whether UI and server live together or separate folders is a structural choice).
- **Persistence approach selection is explicitly out of scope in Architecture**, but folder structure still needs a neutral place for persistence boundaries (without naming a specific database product).

### 3.2 Naming conventions (required for determinism)
- Folder naming style (e.g., `kebab-case` vs `snake_case` vs `camelCase`).
- File naming style (e.g., `kebab-case` for modules vs `PascalCase` for classes).
- Index/exports pattern conventions (whether each component has an `index`/barrel file).

### 3.3 Mapping rules from MDAP module types to folders/files
The prompt enforces “every file maps to exactly one MDAP module.” To meet that deterministically, the structure needs an explicit rule such as:
- For each component (C-01..C-11), create a component folder.
- For each module under that component, create exactly one “primary file” (and optionally a test file) whose header declares that module.
But the exact subfolder taxonomy (e.g., `domain/`, `interface/`, `integration/`, `utility/`) is not locked yet.

### 3.4 Test conventions
- Whether tests are **co-located** with sources or mirrored under a top-level `tests/`.
- Test file naming pattern (`*.test.*`, `*_test.*`, etc.).
- Minimum rule for which modules get tests (the prompt implies “tests for every testable module”).

### 3.5 File header acceptance criteria source
`Folder_Prompt.md` requires each file stub to include **ACCEPTANCE_CRITERIA** entries.
To avoid inventing criteria, the convention must state where criteria come from:
- Epic user story acceptance criteria (US-###-##) and/or PRD acceptance criteria (FR-###).
- If a module spans multiple user stories, whether the file header lists the minimal relevant subset vs a reference pointer.

---

## 4) Minimum Additional Conventions Needed (Proposed, Scope-Minimal)
These proposals are intentionally **stack-agnostic**. They are “convention locks” to make folder generation deterministic once the stack/language is chosen.

### 4.0 — Selected Default Convention Set (Locked for Folder Phase)
Selected option: **Alternative 1** (single codebase; component folders; no type buckets required).

- **Language/runtime**: Python (Django; server-rendered web UI)  
- **Storage (initial)**: SQLite  
- **Naming**: snake_case for all folders/files  
- **Tests**: mirrored `tests/` tree; file naming `test_<module_id>.py`  
- **Acceptance criteria source**: Epic-first; PRD fallback when Epic AC is not available for a referenced responsibility

### 4.1 Organization principle (must remain consistent with modular monolith)
- **Top-level grouping is by Architecture components (C-01..C-11)**.
- **Within each component**, group files by MDAP module type buckets:
  - `domain/` for “Domain Logic”
  - `interface/` for “Interface”
  - `integration/` for “Integration”
  - `utility/` for “Utility”

### 4.2 One-module-one-primary-file rule (satisfies §1 of folder prompt)
- For each MDAP module ID, create exactly one “primary module file” whose header includes:
  - `MODULE: MODULE-###-## — <Module Name>`
  - `EPIC: EPIC-### — <Epic Name>`
  - `RESPONSIBILITY` from MDAP module “Responsibility” line (or MDAP registry name where detailed chunk not present)
  - `EXPORTS` as the module’s “Public Interface” (contract-level, not implementation)
  - `DEPENDS_ON` using module dependencies from `06_MDAP_DEPENDENCIES.md` (module IDs only; file paths derived later)
  - `ACCEPTANCE_CRITERIA` copied from upstream sources in this order (no new criteria authored here):
    1) EPIC user story acceptance criteria (preferred)  
    2) PRD acceptance criteria for the relevant FR (fallback only when EPIC AC is not available for the needed responsibility)
  - `HUMAN_REVIEW: Yes` for the high-risk modules flagged in MDAP/Architecture (e.g., MODULE-010-02, MODULE-006-02, MODULE-006-04, MODULE-007-02)

### 4.3 Source root placeholder (defer actual name until stack chosen)
- Use a placeholder convention in the readiness doc only:
  - “Project source root” = `<SRC_ROOT>/`
  - “Test root” = `<TEST_ROOT>/` (either co-located or mirrored)
This prevents silently deciding `src/` vs `app/` before the stack/language choice is made.

### 4.4 Deterministic component folder naming
- Component folder names should mirror the architecture identifiers:
  - `component-c01-identity/`, `component-c02-scheduling/`, … `component-c11-child-views/`
Rationale: avoids inventing domain names and preserves traceability to the approved architecture component IDs.

---

## 5) Proposed Top-Level Organization Pattern (Architecture-Consistent, Non-Speculative)
Given the modular-monolith architecture, the minimal top-level pattern for the eventual structure (not the full tree) is:
- `<SRC_ROOT>/components/` containing one folder per architecture component (C-01..C-11)
- `<TEST_ROOT>/` mirroring component layout (if tests are not co-located)
- `config/` containing non-secret configuration stubs (exact files depend on runtime/stack decision)

This keeps boundaries aligned to the architecture and supports “one file per module” without introducing extra layers.

---

## 6) Risks of Hallucination / Speculative Structure Generation
### Primary hallucination risks if proceeding without convention locks
- **Accidentally selecting a stack** (file extensions, frameworks, build tooling) when architecture explicitly avoided stack invention.
- **Inventing extra folders** (e.g., repositories/services/controllers) not required by approved artifacts (architectural creep).
- **Creating “shared/” or “common/”** without explicit MDAP ownership (violates “every file maps to exactly one MDAP module”).
- **Fabricating acceptance criteria** to satisfy the header format (must be sourced from PRD/EPIC/MDAP only).

### Stakeholder policy now encoded (FR-019 / FR-101) — structural implications
- **FR-019**: Policy resolved — child-facing display filters inadequate language; raw storage in MODULE-008-02; presentation hook in MODULE-009-02. **Do not** collapse those two concerns into one file; keep storage vs child-view display separated per existing mapping.
- **FR-101**: Policy resolved — optional extended Judge detail for **mother only** lives in MODULE-006-02/03 (`mother_only_reasoning_detail`). **Do not** add a separate “reasoning trail” module unless PRD/MDAP is formally expanded; extend these contracts instead.

---

## 7) One-Pass Folder/File Structure Feasibility (Recommendation)
### Recommendation summary
- Proceeding to the final folder/file structure **in one pass** is not safe until the following are explicitly decided:
  - primary language/runtime (and whether a separate UI codebase exists)
  - naming conventions (folders/files)
  - module-type-to-subfolder mapping (domain/interface/integration/utility)
  - test placement and naming conventions
  - acceptance criteria source rule for file headers (EPIC user stories vs PRD vs both)

### Conditional one-pass path (once conventions are decided)
If the above convention locks are approved, the final folder structure can likely be generated in one pass because:
- the architecture already provides a stable component list and module mapping (C-01..C-11; 38 modules)
- MDAP provides module IDs, responsibilities, and dependency direction
- the folder prompt’s strict constraints can be satisfied mechanically by the “one-module-one-primary-file” rule

---

## Open Items for Human Decision (Structure-Enabling, Minimal Set)
The following items are now locked for the folder-structure phase:
1. **Language/runtime choice**: Python (Django; server-rendered web UI)
2. **UI organization choice**: single repo / single codebase (server-rendered; no separate frontend tree)
3. **Naming conventions**: snake_case
4. **Test conventions**: mirrored `tests/` tree with `test_<module_id>.py`
5. **Acceptance criteria header sourcing rule**: Epic-first; PRD fallback

