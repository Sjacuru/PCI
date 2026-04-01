## development.md — Planning Documentation Standards (Project-Local)

This file defines **how planning artifacts are written** so they remain consistent, reviewable, and traceable across:
**PRD → EPIC → MDAP → Architecture → Folder Structure**.

### Documentation Standards (All Planning Artifacts)
- **Operational over narrative**: Prefer checklists, tables, and explicit mappings over prose.
- **Use canonical IDs**: Reference requirements by **FR-### / NFR-###** exactly as written in the approved PRD.
- **State rationale only when needed**: If a decision is not obvious from a cited requirement, include a short **Rationale** plus the **source** (requirement ID or prior approved artifact).
- **No invented details**: Do not add implementation specifics (stack/frameworks/components) unless the current phase explicitly requires them and upstream artifacts justify them.
- **No “TBD” leakage**: If something is unknown and blocks downstream work, label it as an **Open Question** or **Requires Human Decision** item and treat it as a blocker for advancement when applicable.

### Traceability Requirements
Planning outputs must support backward tracing:
- Every Epic/Module/Component must list:
  - **Source requirement IDs** (FR/NFR) it satisfies, and/or
  - The upstream artifact section it derives from
- Avoid orphaned items. If an item cannot be traced, it must be removed or flagged as scope creep.

### Rationale Rules
Include rationale when:
- Choosing between multiple interpretations of a requirement
- Introducing a constraint that will affect downstream decomposition
- Deferring something (state **why** it is deferred and **where** it will be handled)

Rationale must cite one of:
- A PRD FR/NFR ID
- A constraint recorded in `CONTEXT.md`
- An approved prior-phase output
- For Architecture-only decisions: documented external evidence (per `UNIVERSAL_PHASE_GATES.md` Rule 6)

### Ambiguity Handling
When encountering ambiguity:
- Quote the upstream text causing ambiguity (PRD/Context).
- List the minimal set of plausible interpretations consistent with upstream artifacts.
- Record an **Open Question** with the smallest decision needed from a human to unblock.
- Do not “resolve by assumption.”

### Placeholder Handling
If approved artifacts contain placeholders (e.g., “[PLACEHOLDER …]”):
- Preserve them as-is (do not “fill in” policy/values unless upstream approves).
- Propagate as a clearly flagged dependency for later phases or human decision.

### Consistency With Universal Gates
All planning documentation must remain consistent with:
- `Plan/UNIVERSAL_PHASE_GATES.md` (no auto-chaining; advancement gate; no self-audit statements)
- `Plan/CONTEXT.md` hard constraints and closed clarifications

### Codebase naming (“codified” folders, modules, and constants)

The repository uses **machine-stable, traceable names** on purpose. They look “codified” because they tie the **implementation tree** to **approved planning IDs** (MDAP modules, EPIC/component buckets, PRD requirement IDs). That is a deliberate trade: **grep-ability and audit trails** over short, marketing-style names.

**What the patterns mean**

| Pattern | Role | Typical example |
|--------|------|-----------------|
| `c##_…` component folders | Stable **component bucket** from folder structure / MDAP; sorts predictably; maps to one area of the monolith | `c06_judge_system`, `c07_governance_rules_authority` |
| `module_###_##.py` | **One MDAP module** per file; number matches the approved module ID | `module_006_02.py` → MODULE-006-02 |
| `FR###` / `NFR###` in docs | **Canonical requirement IDs** from the PRD; must not be invented or renumbered locally | FR-035, FR-101 |
| Constants like `FR019_DISPLAY_FILTER_NOTE` | **Explicit boundary markers** where a requirement is acknowledged but not fully decided in code (e.g. policy placeholders) | Ties symbol to PRD for reviewers and search |

**Will we keep it “like that” forever?**

- **Keep stable**: PRD **FR/NFR numbers**, **MODULE-###-##** and **EPIC-###** IDs, and the **mapping** from module → requirement. Those are the contract with planning and reviews.
- **Folders (`c##_…`)**: Likely to stay for the life of the modular monolith unless you do a deliberate **restructure** (new approved folder plan). Renaming is possible but touches imports, tests, and any tooling paths—do it as a **single coordinated rename**, not ad hoc.
- **Python symbols** (`FR019_…`, long dataclass names): **Optional to soften later**. You can introduce shorter internal names or aliases **as long as** headers/comments still cite `MODULE-###-##` and `FR-###`. Prefer one canonical place for the long form (module docstring or a small `traceability` constant) if you shorten public API names.

**Is it easy to change later?**

- **Easy / low risk**: Renaming a **Python identifier** inside one module (with tests and imports updated).
- **Medium**: Renaming **`module_###_##.py`** files (every `import` and test path must follow).
- **Harder**: Renaming **`c##_…` directories** or moving modules between components—treat as a **migration** with a full pass over imports, `Plan/05_FolderSutructure` alignment, and CI.

**Guideline for contributors**: Treat **IDs in file headers** (MODULE, EPIC, FR lists) as authoritative. Treat **folder and file names** as the approved physical layout. Treat **verbose constant names** as documentation for humans and auditors when they encode an unresolved or sensitive requirement boundary.
