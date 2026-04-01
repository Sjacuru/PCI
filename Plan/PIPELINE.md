## PIPELINE.md — Waterfall Planning Pipeline (Project-Local)

This project uses a **document-driven, human-gated** planning pipeline:
**PRD → EPIC → MDAP → Architecture → Folder Structure**.

### Phase Order (Fixed)
1. **PRD** (approved requirements + scope ceiling + personas)
2. **EPIC** (domain epics mapped to PRD FR/NFR)
3. **MDAP** (modules / deliverables mapped to epics)
4. **Architecture** (only decisions justified by requirements and/or evidence)
5. **Folder Structure** (repository layout mapped to modules/components)

### Advancement Expectations (Human Gate Required)
Before moving from Phase N to Phase N+1:
- **Human review is mandatory** (aligns to `UNIVERSAL_PHASE_GATES.md` Rule 1).
- Use the **Advancement Gate Sign-Off Template** from `UNIVERSAL_PHASE_GATES.md` (Rule 10).
- If any gate check fails (scope, traceability, flagged items, completeness), **do not advance**.

### Cross-Phase Consistency Rules
- **Single source of truth**: Downstream phases must not override upstream approved decisions. If a conflict is found, it must be **flagged** and resolved via human decision.
- **No scope creep**: No new features/requirements/personas may be added beyond the approved PRD scope ceiling.
- **Traceability chain required** (aligns to `UNIVERSAL_PHASE_GATES.md` Rule 4):
  - PRD (FR/NFR) → EPIC → MDAP Module → Architecture Component/Boundary → Folder/File
- **Preserve identifiers**: Keep FR/NFR IDs and phase IDs exactly as authored upstream.
- **Flagged items block advancement**: Anything marked “requires human review” is a blocker until resolved and documented (aligns to `UNIVERSAL_PHASE_GATES.md` Rule 5).

### Canonical Inputs (Read Order / Priority)
When documents disagree, resolve using this precedence:
1. **Approved PRD** (`Plan/01_PRD/PRD.md`)
2. `Plan/CONTEXT.md` (continuity + hard constraints; **content is immutable** for this project)
3. `Plan/UNIVERSAL_PHASE_GATES.md` (global governance)
4. Project-local governance (`Plan/agents.md`, `Plan/development.md`, this file)
5. Current phase prompt + approved prior phase outputs

### Artifact Locations (Operational Convention)
- **PRD**: `Plan/01_PRD/`
- **EPIC**: `Plan/02_EPIC/`
- Subsequent phases: use their phase folders (existing or newly created as part of that phase) and keep prompts/outputs colocated per phase.

### What “Done” Means for a Phase
A phase is considered complete only when:
- All required sections/artifacts for that phase exist
- Open questions and “requires human review” items are explicitly listed (not hidden)
- A human completes the gate checklist and approves advancement

### TCI implementation trace (repository; non-gating)
- **Phase 3 — Requests/Cases + History Surfaces** (`Implementation_Prompt.md`): implemented in-repo modules **MODULE-005-01..04**, **MODULE-008-01** (taxonomy extended for time requests, commands, time changes), **MODULE-008-03..06**, with matching tests under `tests/tci/components/c05_requests_cases_decisions/` and `tests/tci/components/c09_history_audit/`. In-memory contracts only; persistence and Django wiring remain architecture-phase work.
- **Phase 4 — Child Views + Optional Deferred Capability** (`Implementation_Prompt.md`): **MODULE-009-01** (child status view contract; decided requests via `closed_requests_for_child` when not in admin queue) and **MODULE-009-03** (FR-040 visibility preference vs effective FR-039 behavior), with tests under `tests/tci/components/c11_child_views_privacy/`. FR-019 / FR-101 not reinterpreted here; they remain encoded in their owning modules.
- **Phase 5 — Remaining core/support modules** (`Implementation_Prompt.md`): **MODULE-010-01** (household rules registry: severity, reward/penalty), **MODULE-010-03** (FR-036 low-risk auto path + audit records), **MODULE-007-01** (voice/direct intake envelope + routing + command log), **MODULE-007-03** (clarification vs execution), **MODULE-007-04** (FR-027 intent confirmation + FR-104-aligned high/low command band), **MODULE-004-04** (session-related FR-104 impact surface), **MODULE-006-01** (FR-029 seven read-only Judge categories + rules slice from MODULE-010-01), with tests under the matching `tests/tci/components/` trees. STT/NLP, Django, and persistence remain out of scope for these contracts.

### Module `HUMAN_REVIEW` resolutions (repository; audit trail)
Aligned with `UNIVERSAL_PHASE_GATES.md` Rule 2C: when a module was previously flagged `HUMAN_REVIEW: Yes` in its header, clearing that flag is recorded here (not a substitute for production security review of deployed systems).

| Module | Prior flag | Resolution | Date |
|--------|------------|------------|------|
| **MODULE-007-02** | Yes — command routing safety | FR-103 behavior is fully specified in `tci/components/c08_commands/module_007_02.py` (95% threshold, ambiguous → clarification only, no handler key); acceptance tests in `tests/tci/components/c08_commands/test_module_007_02.py`. Header updated to `HUMAN_REVIEW: No`. | 2026-04-01 |
| **MODULE-006-02** | Yes — Judge evaluation envelope + FR-101 reasoning visibility | FR-099/FR-101 contracts encoded in `tci/components/c06_judge_system/module_006_02.py` (`EvaluationOutput`, `build_evaluation_output_contract`, FR-101 helpers); acceptance tests in `tests/tci/components/c06_judge_system/test_module_006_02.py`. Header updated to `HUMAN_REVIEW: No`. LLM/runtime and DB layers remain out of module scope. | 2026-04-01 |
| **MODULE-006-04** | Yes — no autonomous execution / mother approval gating | FR-100 enforced in `tci/components/c06_judge_system/module_006_04.py` (`judge_proposal_executable` → MODULE-010-02, all Judge proposals treated as high-impact for the gate); acceptance tests in `tests/tci/components/c06_judge_system/test_module_006_04.py`. Header updated to `HUMAN_REVIEW: No`. Integration must still call this guard before executing proposals. | 2026-04-01 |
| **MODULE-008-02** | Yes — observation logging + FR-019 display boundary | FR-018..FR-021 and FR-019 scope documentation in `tci/components/c10_observations/module_008_02.py` (`ObservationRecord`, `create_observation`, `FR019_CONTENT_FILTER_SCOPE_NOTE`); acceptance tests in `tests/tci/components/c10_observations/test_module_008_02.py`. Header updated to `HUMAN_REVIEW: No`. Lexicon/NLP filtering not in module scope. | 2026-04-01 |
| **MODULE-001-01** | Yes — household boundary | FR-001 contract in `tci/components/c01_identity_household/module_001_01.py`; tests in `tests/tci/components/c01_identity_household/test_module_001_01.py`. | 2026-04-01 |
| **MODULE-001-02** | Yes — authority / roles | FR-002 in `module_001_02.py`; tests in `test_module_001_02.py`. | 2026-04-01 |
| **MODULE-001-03** | Yes — child profiles | FR-003/FR-004 in `module_001_03.py`; tests in `test_module_001_03.py`. | 2026-04-01 |
| **MODULE-003-03** | Yes — balance integrity | FR-011..FR-013 in `module_003_03.py`; tests in `test_module_003_03.py`. | 2026-04-01 |
| **MODULE-006-03** | Yes — Judge summary storage | FR-034 + FR-101 pass-through in `module_006_03.py`; tests in `test_module_006_03.py`. | 2026-04-01 |
| **MODULE-009-02** | Yes — child privacy filter | FR-039/FR-019 boundaries in `module_009_02.py`; tests in `test_module_009_02.py`. | 2026-04-01 |
| **MODULE-010-02** | Yes — mother/father authority gate | FR-035/FR-105 in `module_010_02.py`; tests in `test_module_010_02.py`. | 2026-04-01 |
| **`tci/settings.py`** | Yes — Django config safety | Minimal settings scaffold; production env vars required for deploy. | 2026-04-01 |
| **`tci/urls.py`** | Yes — URL routing boundary | Stub `urlpatterns`; routes TBD with UI. | 2026-04-01 |
