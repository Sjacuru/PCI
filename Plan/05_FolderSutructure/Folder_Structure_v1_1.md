## Folder & File Structure v1.1 — Django Modular Monolith (Stubs Only)

### Canonical Inputs (Read-Only)
- `Plan/01_PRD/PRD.md`
- `Plan/02_EPIC/EPIC.md`
- `Plan/03_MDAP/MDAP.md`
- `Plan/03_MDAP/06_MDAP_DEPENDENCIES.md`
- `Plan/03_MDAP/07_MDAP_COVERAGE_AUDIT.md`
- `Plan/04_Architecture/Architecture.md`
- `Plan/05_FolderSutructure/00_FOLDER_SCOPE_LOCK.md`
- `Plan/CONTEXT.md`
- Governance: `Plan/UNIVERSAL_PHASE_GATES.md`, `Plan/agents.md`, `Plan/PIPELINE.md`, `Plan/development.md`, `Plan/README_PLAN.md`
- `Plan/05_FolderSutructure/Folder_Prompt.md`

### Scope Boundary
- This is a **structure + stub** plan only: **no business logic**, no algorithms, no implementation.
- Canonical identifiers (FR/NFR, EPIC-###, MODULE-###-##) are preserved exactly.
- **FR-019** and **FR-101** are **resolved at policy level** in implementation and `Plan/CONTEXT.md` (`implementation_stakeholder_resolutions`) and `Plan/03_MDAP/MDAP.md` Section 6. This folder plan still keeps the same file boundaries (MODULE-008-02 vs MODULE-009-02; MODULE-006-02/03 for Judge).

### v1.1 Corrections (Implementation-Critical; Scope-Preserving)
- Invalid Python filenames containing hyphens were replaced with Python-safe `snake_case` filenames (underscores) while preserving canonical `MODULE-###-##` IDs in headers and manifests.
- Clarified mapping rules: **each MDAP module maps to exactly one primary source file**; supporting artifacts (unit test file and optional directly-associated template file) are permitted for that same module.
- Template filenames normalized to the approved `snake_case` convention.
- Replaced ambiguous “Total Files: 0” wording with explicit “document creates no files” + planned scaffolding counts.
- Explicitly declared the limited allowed categories of non-module files.
- No changes to approved module ownership, component grouping, Epic mapping, or scope.

---

### 1. Naming Convention Declaration
Architecture Pattern: **Modular Monolith (strict component boundaries)** (`Plan/04_Architecture/Architecture.md`)

Naming Rules (from `Plan/05_FolderSutructure/00_FOLDER_SCOPE_LOCK.md`):
- **Folders**: `snake_case`
- **Files**: `snake_case`
- **Modules (primary source stubs)**: **one module → one primary module stub file** using Python-safe underscores derived from the canonical module ID: `module_<epic3>_<module2>.py`  
  Example: `MODULE-010-02` → `module_010_02.py`
- **Tests (supporting artifacts)**: mirrored `tests/` tree, file naming `test_module_<epic3>_<module2>.py`  
  Example: `MODULE-010-02` → `test_module_010_02.py`

Canonical ID preservation rule:
- Canonical identifiers (e.g., `MODULE-010-02`) are preserved **exactly** in file headers and in documentation tables.
- Filenames use **underscore-normalized** forms to remain valid and idiomatic in Python imports.

Language/runtime conventions:
- **Python** with **Django** (server-rendered UI)
- **SQLite** initially

Acceptance Criteria sourcing rule:
- **Epic user story acceptance criteria first**
- **PRD acceptance criteria fallback** only when Epic AC is not available for the required responsibility

Traceability + mapping rules (clarified):
- **Module → primary file rule**: each MDAP module maps to **exactly one primary** source stub file under `tci/components/**/module_<epic3>_<module2>.py`.
- **Supporting artifacts permitted (same module)**:
  - Exactly one mirrored **unit test stub** file under `tests/tci/components/**/test_module_<epic3>_<module2>.py`
  - If the module type includes “Interface”, exactly one directly-associated **template stub** file under `tci/templates/module_<epic3>_<module2>.html`
- **Per-file traceability rule**: every individual file maps to **exactly one** MDAP module **except** explicitly allowed non-module files (see below).

Non-module files (explicitly allowed, strictly limited):
- Required **configuration** files (e.g., `tci/settings.py`, `requirements.txt`, `.gitignore`)
- Required **entry-point** files (e.g., `manage.py`, `tci/urls.py`, `tci/wsgi.py`, `tci/asgi.py`)
- Required **package markers** (Python `__init__.py` files to make packages importable)
- Required **environment templates** (e.g., `.env.example` only; no secrets)
- Required **repository metadata/docs** (e.g., `README.md`)

Rationale:
- Keeps structure minimal (NFR-004 low-maintenance) and consistent with a single-household modular monolith.
- Provides deterministic file naming that enforces traceability (`Folder_Prompt.md` §1).

---

### 2. Module-to-File Mapping
Consolidation shown: modules grouped by **Architecture component** (C-01..C-11) from the Architecture 7A note.

**Component folder convention**
- Source root: `tci/`
- Component root: `tci/components/<component_folder>/`
- Component folder names map 1:1 to Architecture components:
  - C-01 → `c01_identity_household`
  - C-02 → `c02_scheduling_calendar`
  - C-03 → `c03_time_balance_consumption`
  - C-04 → `c04_sessions_stop_state`
  - C-05 → `c05_requests_cases_decisions`
  - C-06 → `c06_judge_system`
  - C-07 → `c07_governance_rules_authority`
  - C-08 → `c08_commands`
  - C-09 → `c09_history_audit`
  - C-10 → `c10_observations`
  - C-11 → `c11_child_views_privacy`

**Interface templates**
- For modules whose MDAP registry type includes “Interface”, create exactly one template stub **for that same module**:
  - `tci/templates/module_<epic3>_<module2>.html`
This keeps server-rendered UI scaffolding minimal without introducing extra untraced UI layers.

Per-module file set (deterministic):
- **Always**: 1 primary module stub: `tci/components/<component>/module_<epic3>_<module2>.py`
- **Always**: 1 unit test stub: `tests/tci/components/<component>/test_module_<epic3>_<module2>.py`
- **Only if module type includes “Interface”**: 1 template stub: `tci/templates/module_<epic3>_<module2>.html`

Normalization rule (deterministic):
- Convert `MODULE-EEE-MM` to filename suffix `EEE_MM` (zero-padded as in the canonical ID).

| Module ID | Module Name | Type (MDAP) | Component | Files Created |
| --- | --- | --- | --- | --- |
| MODULE-001-01 | Household Boundary & Record Association | Domain Logic | C-01 | `tci/components/c01_identity_household/module_001_01.py`, `tests/tci/components/c01_identity_household/test_module_001_01.py` |
| MODULE-001-02 | Role Model (Mother/Father/Child) + Permission Predicates | Domain Logic | C-01 | `tci/components/c01_identity_household/module_001_02.py`, `tests/tci/components/c01_identity_household/test_module_001_02.py` |
| MODULE-001-03 | Child Profile Management | Domain Logic / Interface | C-01 | `tci/components/c01_identity_household/module_001_03.py`, `tci/templates/module_001_03.html`, `tests/tci/components/c01_identity_household/test_module_001_03.py` |
| MODULE-002-01 | Weekly Schedule Definition (Mon–Sun, HH:MM) | Domain Logic | C-02 | `tci/components/c02_scheduling_calendar/module_002_01.py`, `tests/tci/components/c02_scheduling_calendar/test_module_002_01.py` |
| MODULE-002-02 | Schedule Replication / Active Pattern | Domain Logic | C-02 | `tci/components/c02_scheduling_calendar/module_002_02.py`, `tests/tci/components/c02_scheduling_calendar/test_module_002_02.py` |
| MODULE-002-03 | Day Resolution + Within-Week Carryover Semantics | Domain Logic | C-02 | `tci/components/c02_scheduling_calendar/module_002_03.py`, `tests/tci/components/c02_scheduling_calendar/test_module_002_03.py` |
| MODULE-003-01 | Time Balance View Model (Allowed vs Consumed, HH:MM) | Domain Logic / Interface | C-03 | `tci/components/c03_time_balance_consumption/module_003_01.py`, `tci/templates/module_003_01.html`, `tests/tci/components/c03_time_balance_consumption/test_module_003_01.py` |
| MODULE-003-02 | Session Consumption Ledger Semantics (1:1, 10-minute updates, retroactive start) | Domain Logic | C-03 | `tci/components/c03_time_balance_consumption/module_003_02.py`, `tests/tci/components/c03_time_balance_consumption/test_module_003_02.py` |
| MODULE-003-03 | Manual Adjustments + Negative Balance + Weekly Debt Reset Semantics | Domain Logic | C-03 | `tci/components/c03_time_balance_consumption/module_003_03.py`, `tests/tci/components/c03_time_balance_consumption/test_module_003_03.py` |
| MODULE-004-01 | Session Request Classification (Normal vs Exceptional) | Domain Logic | C-04 | `tci/components/c04_sessions_stop_state/module_004_01.py`, `tests/tci/components/c04_sessions_stop_state/test_module_004_01.py` |
| MODULE-004-02 | Session Lifecycle (Start/Stop) Contract | Domain Logic | C-04 | `tci/components/c04_sessions_stop_state/module_004_02.py`, `tests/tci/components/c04_sessions_stop_state/test_module_004_02.py` |
| MODULE-004-03 | Administrative Stop-State Enforcement | Domain Logic | C-04 | `tci/components/c04_sessions_stop_state/module_004_03.py`, `tests/tci/components/c04_sessions_stop_state/test_module_004_03.py` |
| MODULE-004-04 | Action Risk Classification Surface (Session-Related) | Utility | C-04 | `tci/components/c04_sessions_stop_state/module_004_04.py`, `tests/tci/components/c04_sessions_stop_state/test_module_004_04.py` |
| MODULE-005-01 | Child Time Request Intake + Admin Review Queue Contract | Domain Logic / Interface | C-05 | `tci/components/c05_requests_cases_decisions/module_005_01.py`, `tci/templates/module_005_01.html`, `tests/tci/components/c05_requests_cases_decisions/test_module_005_01.py` |
| MODULE-005-02 | Judge Evaluation Trigger + Linkage (Requests/Cases) | Integration | C-05 | `tci/components/c05_requests_cases_decisions/module_005_02.py`, `tests/tci/components/c05_requests_cases_decisions/test_module_005_02.py` |
| MODULE-005-03 | Case Construction + Submission Contract (Admin) | Domain Logic / Interface | C-05 | `tci/components/c05_requests_cases_decisions/module_005_03.py`, `tci/templates/module_005_03.html`, `tests/tci/components/c05_requests_cases_decisions/test_module_005_03.py` |
| MODULE-005-04 | Final Decision Recording + Manual Escalation Control | Domain Logic | C-05 | `tci/components/c05_requests_cases_decisions/module_005_04.py`, `tests/tci/components/c05_requests_cases_decisions/test_module_005_04.py` |
| MODULE-006-01 | Judge Input Assembly Contract (Seven Data Categories) | Integration | C-06 | `tci/components/c06_judge_system/module_006_01.py`, `tests/tci/components/c06_judge_system/test_module_006_01.py` |
| MODULE-006-02 | Judge Evaluation Envelope (Recommendation + Optional Proposed Action) | Domain Logic | C-06 | `tci/components/c06_judge_system/module_006_02.py`, `tests/tci/components/c06_judge_system/test_module_006_02.py` |
| MODULE-006-03 | Judge Summary Storage + Linkage Contract | Domain Logic | C-06 | `tci/components/c06_judge_system/module_006_03.py`, `tests/tci/components/c06_judge_system/test_module_006_03.py` |
| MODULE-006-04 | No-Autonomous-Execution Guard (Mother Approval Required) | Utility | C-06 | `tci/components/c06_judge_system/module_006_04.py`, `tests/tci/components/c06_judge_system/test_module_006_04.py` |
| MODULE-007-01 | Command Intake Envelope (Voice + Direct) | Interface | C-08 | `tci/components/c08_commands/module_007_01.py`, `tci/templates/module_007_01.html`, `tests/tci/components/c08_commands/test_module_007_01.py` |
| MODULE-007-02 | Supported Command Type Mapping + Routing Contract | Domain Logic | C-08 | `tci/components/c08_commands/module_007_02.py`, `tests/tci/components/c08_commands/test_module_007_02.py` |
| MODULE-007-03 | Clarification Contract (Unsupported/Ambiguous) | Utility | C-08 | `tci/components/c08_commands/module_007_03.py`, `tests/tci/components/c08_commands/test_module_007_03.py` |
| MODULE-007-04 | Intent Confirmation Contract (High-Impact vs Low-Risk) | Utility | C-08 | `tci/components/c08_commands/module_007_04.py`, `tests/tci/components/c08_commands/test_module_007_04.py` |
| MODULE-008-01 | Record Type Taxonomy Contract | Utility | C-09 | `tci/components/c09_history_audit/module_008_01.py`, `tests/tci/components/c09_history_audit/test_module_008_01.py` |
| MODULE-008-03 | Command History Logging Contract | Domain Logic | C-09 | `tci/components/c09_history_audit/module_008_03.py`, `tests/tci/components/c09_history_audit/test_module_008_03.py` |
| MODULE-008-04 | Time Change Logging Contract | Domain Logic | C-09 | `tci/components/c09_history_audit/module_008_04.py`, `tests/tci/components/c09_history_audit/test_module_008_04.py` |
| MODULE-008-05 | Final Decision Logging Contract + Origin Linkage | Domain Logic | C-09 | `tci/components/c09_history_audit/module_008_05.py`, `tests/tci/components/c09_history_audit/test_module_008_05.py` |
| MODULE-008-06 | Admin Child History View Contract (Across Record Types) | Interface | C-09 | `tci/components/c09_history_audit/module_008_06.py`, `tci/templates/module_008_06.html`, `tests/tci/components/c09_history_audit/test_module_008_06.py` |
| MODULE-008-02 | Observation Logging Contract (Admin + Child; Free Text; Positive/Negative) | Domain Logic | C-10 | `tci/components/c10_observations/module_008_02.py`, `tests/tci/components/c10_observations/test_module_008_02.py` |
| MODULE-009-01 | Child Status View Contract (Balance/Schedule/Requests/Decision Summaries) | Interface | C-11 | `tci/components/c11_child_views_privacy/module_009_01.py`, `tci/templates/module_009_01.html`, `tests/tci/components/c11_child_views_privacy/test_module_009_01.py` |
| MODULE-009-02 | Default Privacy Filter (Hide Raw Admin Observations) | Domain Logic | C-11 | `tci/components/c11_child_views_privacy/module_009_02.py`, `tests/tci/components/c11_child_views_privacy/test_module_009_02.py` |
| MODULE-009-03 | Optional Visibility Configuration Contract (Deferred Capability) | Utility | C-11 | `tci/components/c11_child_views_privacy/module_009_03.py`, `tests/tci/components/c11_child_views_privacy/test_module_009_03.py` |
| MODULE-010-01 | Household Rules Registry + Retrieval Contract | Domain Logic | C-07 | `tci/components/c07_governance_rules_authority/module_010_01.py`, `tests/tci/components/c07_governance_rules_authority/test_module_010_01.py` |
| MODULE-010-02 | Approval Gate + Authority Enforcement Contract (Mother Final, Father Proxy) | Domain Logic | C-07 | `tci/components/c07_governance_rules_authority/module_010_02.py`, `tests/tci/components/c07_governance_rules_authority/test_module_010_02.py` |
| MODULE-010-03 | Low-Risk Auto-Execution Eligibility Contract | Utility | C-07 | `tci/components/c07_governance_rules_authority/module_010_03.py`, `tests/tci/components/c07_governance_rules_authority/test_module_010_03.py` |
| MODULE-010-04 | Decision Reversal Contract (Immutable History Preserved) | Domain Logic | C-07 | `tci/components/c07_governance_rules_authority/module_010_04.py`, `tests/tci/components/c07_governance_rules_authority/test_module_010_04.py` |

---

### 3. Environment and Configuration Files
Minimal Django-oriented configuration for local development (server-rendered UI + SQLite), without deployment/tooling additions.

| File | Purpose | Contains Secrets? | Committed? | Handled By |
| --- | --- | --- | --- | --- |
| `.env.example` | Template for environment variables (no secrets) | No | Yes | Developers copy to `.env` |
| `.env` | Local environment values (may include secrets) | Yes | No (`.gitignore`) | Local developer setup |
| `.gitignore` | Ignore local artifacts (e.g., `.env`, `*.sqlite3`, `__pycache__/`) | N/A | Yes | Repo |
| `requirements.txt` | Python dependencies (Django, test runner) | No | Yes | Repo |
| `manage.py` | Django management entry point | No | Yes | Repo |
| `tci/settings.py` | Django settings (SQLite config; templates; installed apps) | No | Yes | Repo |
| `tci/urls.py` | URL routing entry point (server-rendered views) | No | Yes | Repo |
| `tci/wsgi.py` | WSGI entry point | No | Yes | Repo |
| `tci/asgi.py` | ASGI entry point | No | Yes | Repo |

---

### 4. Full Folder and File Tree
```
project_root/
├── .env.example
├── .gitignore
├── README.md
├── manage.py
├── requirements.txt
├── tci/
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   ├── components/
│   │   ├── __init__.py
│   │   ├── c01_identity_household/
│   │   │   ├── __init__.py
│   │   │   ├── module_001_01.py
│   │   │   ├── module_001_02.py
│   │   │   └── module_001_03.py
│   │   ├── c02_scheduling_calendar/
│   │   │   ├── __init__.py
│   │   │   ├── module_002_01.py
│   │   │   ├── module_002_02.py
│   │   │   └── module_002_03.py
│   │   ├── c03_time_balance_consumption/
│   │   │   ├── __init__.py
│   │   │   ├── module_003_01.py
│   │   │   ├── module_003_02.py
│   │   │   └── module_003_03.py
│   │   ├── c04_sessions_stop_state/
│   │   │   ├── __init__.py
│   │   │   ├── module_004_01.py
│   │   │   ├── module_004_02.py
│   │   │   ├── module_004_03.py
│   │   │   └── module_004_04.py
│   │   ├── c05_requests_cases_decisions/
│   │   │   ├── __init__.py
│   │   │   ├── module_005_01.py
│   │   │   ├── module_005_02.py
│   │   │   ├── module_005_03.py
│   │   │   └── module_005_04.py
│   │   ├── c06_judge_system/
│   │   │   ├── __init__.py
│   │   │   ├── module_006_01.py
│   │   │   ├── module_006_02.py
│   │   │   ├── module_006_03.py
│   │   │   └── module_006_04.py
│   │   ├── c07_governance_rules_authority/
│   │   │   ├── __init__.py
│   │   │   ├── module_010_01.py
│   │   │   ├── module_010_02.py
│   │   │   ├── module_010_03.py
│   │   │   ├── module_010_04.py
│   │   ├── c08_commands/
│   │   │   ├── __init__.py
│   │   │   ├── module_007_01.py
│   │   │   ├── module_007_02.py
│   │   │   ├── module_007_03.py
│   │   │   └── module_007_04.py
│   │   ├── c09_history_audit/
│   │   │   ├── __init__.py
│   │   │   ├── module_008_01.py
│   │   │   ├── module_008_03.py
│   │   │   ├── module_008_04.py
│   │   │   ├── module_008_05.py
│   │   │   └── module_008_06.py
│   │   ├── c10_observations/
│   │   │   ├── __init__.py
│   │   │   └── module_008_02.py
│   │   └── c11_child_views_privacy/
│   │       ├── __init__.py
│   │       ├── module_009_01.py
│   │       ├── module_009_02.py
│   │       └── module_009_03.py
│   └── templates/
│       ├── module_001_03.html
│       ├── module_003_01.html
│       ├── module_005_01.html
│       ├── module_005_03.html
│       ├── module_007_01.html
│       ├── module_008_06.html
│       └── module_009_01.html
└── tests/
    ├── __init__.py
    └── tci/
        ├── __init__.py
        └── components/
            ├── __init__.py
            ├── c01_identity_household/
            │   ├── __init__.py
            │   ├── test_module_001_01.py
            │   ├── test_module_001_02.py
            │   └── test_module_001_03.py
            ├── c02_scheduling_calendar/
            │   ├── __init__.py
            │   ├── test_module_002_01.py
            │   ├── test_module_002_02.py
            │   └── test_module_002_03.py
            ├── c03_time_balance_consumption/
            │   ├── __init__.py
            │   ├── test_module_003_01.py
            │   ├── test_module_003_02.py
            │   └── test_module_003_03.py
            ├── c04_sessions_stop_state/
            │   ├── __init__.py
            │   ├── test_module_004_01.py
            │   ├── test_module_004_02.py
            │   ├── test_module_004_03.py
            │   └── test_module_004_04.py
            ├── c05_requests_cases_decisions/
            │   ├── __init__.py
            │   ├── test_module_005_01.py
            │   ├── test_module_005_02.py
            │   ├── test_module_005_03.py
            │   └── test_module_005_04.py
            ├── c06_judge_system/
            │   ├── __init__.py
            │   ├── test_module_006_01.py
            │   ├── test_module_006_02.py
            │   ├── test_module_006_03.py
            │   └── test_module_006_04.py
            ├── c07_governance_rules_authority/
            │   ├── __init__.py
            │   ├── test_module_010_01.py
            │   ├── test_module_010_02.py
            │   ├── test_module_010_03.py
            │   └── test_module_010_04.py
            ├── c08_commands/
            │   ├── __init__.py
            │   ├── test_module_007_01.py
            │   ├── test_module_007_02.py
            │   ├── test_module_007_03.py
            │   └── test_module_007_04.py
            ├── c09_history_audit/
            │   ├── __init__.py
            │   ├── test_module_008_01.py
            │   ├── test_module_008_03.py
            │   ├── test_module_008_04.py
            │   ├── test_module_008_05.py
            │   └── test_module_008_06.py
            ├── c10_observations/
            │   ├── __init__.py
            │   └── test_module_008_02.py
            └── c11_child_views_privacy/
                ├── __init__.py
                ├── test_module_009_01.py
                ├── test_module_009_02.py
                └── test_module_009_03.py
```

---

### 5. File Manifest
Legend:
- **Flagged**: Yes when human review is required (authority enforcement, Judge, privacy, security-sensitive boundaries, or high-risk modules flagged in MDAP/Architecture).
- **Module ID**: “(config)”, “(entry point)”, “(shared)” only for explicitly allowed non-module files.

| File Path | Module ID | Epic ID | Responsibility | Exports | Flagged |
| --- | --- | --- | --- | --- | --- |
| manage.py | (entry point) | (N/A) | Django management entry point | N/A | No |
| tci/settings.py | (config) | (N/A) | Django settings for local modular monolith + SQLite | N/A | Yes — config safety |
| tci/urls.py | (entry point) | (N/A) | Route HTTP URLs to server-rendered module view stubs | N/A | Yes — boundary routing |
| tci/wsgi.py | (entry point) | (N/A) | WSGI entry point | N/A | No |
| tci/asgi.py | (entry point) | (N/A) | ASGI entry point | N/A | No |
| .env.example | (config) | (N/A) | Environment variable template | N/A | No |
| .gitignore | (config) | (N/A) | Ignore secrets and local artifacts | N/A | No |
| requirements.txt | (config) | (N/A) | Dependency list (Django + tests) | N/A | No |
| README.md | (shared) | (N/A) | Project usage notes (non-functional) | N/A | No |
| tci/components/c01_identity_household/module_001_01.py | MODULE-001-01 | EPIC-001 | Household boundary + record association contract | Contract functions (stub) | Yes — identity boundary |
| tci/components/c01_identity_household/module_001_02.py | MODULE-001-02 | EPIC-001 | Role model + permission predicate contract | Contract functions (stub) | Yes — authority boundary |
| tci/components/c01_identity_household/module_001_03.py | MODULE-001-03 | EPIC-001 | Child profile management contract | Contract functions (stub) | Yes — identity boundary |
| tci/templates/module_001_03.html | MODULE-001-03 | EPIC-001 | Server-rendered UI stub for child profile management | Template stub | No |
| tci/components/c02_scheduling_calendar/module_002_01.py | MODULE-002-01 | EPIC-002 | Weekly schedule definition contract | Contract functions (stub) | No |
| tci/components/c02_scheduling_calendar/module_002_02.py | MODULE-002-02 | EPIC-002 | Schedule replication / active pattern contract | Contract functions (stub) | No |
| tci/components/c02_scheduling_calendar/module_002_03.py | MODULE-002-03 | EPIC-002 | Day resolution + within-week carryover semantics | Contract functions (stub) | No |
| tci/components/c03_time_balance_consumption/module_003_01.py | MODULE-003-01 | EPIC-003 | Time balance view model contract | Contract functions (stub) | No |
| tci/templates/module_003_01.html | MODULE-003-01 | EPIC-003 | Server-rendered UI stub for time balance view | Template stub | No |
| tci/components/c03_time_balance_consumption/module_003_02.py | MODULE-003-02 | EPIC-003 | Consumption ledger semantics contract | Contract functions (stub) | No |
| tci/components/c03_time_balance_consumption/module_003_03.py | MODULE-003-03 | EPIC-003 | Manual adjustments + negative balance + weekly reset contract | Contract functions (stub) | Yes — balance integrity |
| tci/components/c04_sessions_stop_state/module_004_01.py | MODULE-004-01 | EPIC-004 | Session classification contract | Contract functions (stub) | No |
| tci/components/c04_sessions_stop_state/module_004_02.py | MODULE-004-02 | EPIC-004 | Session lifecycle contract | Contract functions (stub) | No |
| tci/components/c04_sessions_stop_state/module_004_03.py | MODULE-004-03 | EPIC-004 | Administrative stop-state enforcement contract | Contract functions (stub) | Yes — enforcement boundary |
| tci/components/c04_sessions_stop_state/module_004_04.py | MODULE-004-04 | EPIC-004 | Session action risk classification surface | Mapping contract (stub) | Yes — approval coupling |
| tci/components/c05_requests_cases_decisions/module_005_01.py | MODULE-005-01 | EPIC-005 | Request intake + admin queue contract | Contract functions (stub) | No |
| tci/templates/module_005_01.html | MODULE-005-01 | EPIC-005 | Server-rendered UI stub for request intake/queue | Template stub | No |
| tci/components/c05_requests_cases_decisions/module_005_02.py | MODULE-005-02 | EPIC-005 | Judge trigger + linkage contract | Contract functions (stub) | Yes — Judge integration |
| tci/components/c05_requests_cases_decisions/module_005_03.py | MODULE-005-03 | EPIC-005 | Case construction + submission contract | Contract functions (stub) | Yes — Judge integration |
| tci/templates/module_005_03.html | MODULE-005-03 | EPIC-005 | Server-rendered UI stub for case submission | Template stub | No |
| tci/components/c05_requests_cases_decisions/module_005_04.py | MODULE-005-04 | EPIC-005 | Final decision recording + escalation control | Contract functions (stub) | Yes — decision integrity |
| tci/components/c06_judge_system/module_006_01.py | MODULE-006-01 | EPIC-006 | Judge input assembly contract (7 categories) | Contract functions (stub) | Yes — Judge |
| tci/components/c06_judge_system/module_006_02.py | MODULE-006-02 | EPIC-006 | Judge evaluation envelope contract | Contract functions (stub) | Yes — Judge (high-risk); FR-101 policy encoded |
| tci/components/c06_judge_system/module_006_03.py | MODULE-006-03 | EPIC-006 | Judge summary storage + linkage contract | Contract functions | No — FR-101 policy encoded (mother-only extended detail); see CONTEXT / MDAP §6 |
| tci/components/c06_judge_system/module_006_04.py | MODULE-006-04 | EPIC-006 | No-autonomous-execution guard contract | Contract functions (stub) | Yes — authority safety |
| tci/components/c07_governance_rules_authority/module_010_01.py | MODULE-010-01 | EPIC-010 | Rules registry + retrieval contract | Contract functions (stub) | Yes — governance |
| tci/components/c07_governance_rules_authority/module_010_02.py | MODULE-010-02 | EPIC-010 | Approval gate + authority enforcement contract | Contract functions (stub) | Yes — authority safety (high-risk) |
| tci/components/c07_governance_rules_authority/module_010_03.py | MODULE-010-03 | EPIC-010 | Low-risk auto-execution eligibility contract | Contract functions (stub) | Yes — safety coupling |
| tci/components/c07_governance_rules_authority/module_010_04.py | MODULE-010-04 | EPIC-010 | Decision reversal contract | Contract functions (stub) | Yes — immutability |
| tci/components/c08_commands/module_007_01.py | MODULE-007-01 | EPIC-007 | Command intake envelope contract | Contract functions (stub) | Yes — command boundary |
| tci/templates/module_007_01.html | MODULE-007-01 | EPIC-007 | Server-rendered UI stub for direct command intake | Template stub | No |
| tci/components/c08_commands/module_007_02.py | MODULE-007-02 | EPIC-007 | Command mapping + routing contract | Contract functions (stub) | Yes — routing (high-risk) |
| tci/components/c08_commands/module_007_03.py | MODULE-007-03 | EPIC-007 | Clarification contract | Contract functions (stub) | Yes — safety |
| tci/components/c08_commands/module_007_04.py | MODULE-007-04 | EPIC-007 | Intent confirmation contract | Contract functions (stub) | Yes — safety |
| tci/components/c09_history_audit/module_008_01.py | MODULE-008-01 | EPIC-008 | Record type taxonomy contract | Contract functions (stub) | No |
| tci/components/c09_history_audit/module_008_03.py | MODULE-008-03 | EPIC-008 | Command history logging contract | Contract functions (stub) | No |
| tci/components/c09_history_audit/module_008_04.py | MODULE-008-04 | EPIC-008 | Time change logging contract | Contract functions (stub) | No |
| tci/components/c09_history_audit/module_008_05.py | MODULE-008-05 | EPIC-008 | Final decision logging contract | Contract functions (stub) | Yes — audit integrity |
| tci/components/c09_history_audit/module_008_06.py | MODULE-008-06 | EPIC-008 | Admin child history view contract | Contract functions (stub) | Yes — privacy boundary |
| tci/templates/module_008_06.html | MODULE-008-06 | EPIC-008 | Server-rendered UI stub for admin history view | Template stub | Yes — privacy boundary |
| tci/components/c10_observations/module_008_02.py | MODULE-008-02 | EPIC-008 | Observation logging contract | Contract functions | No — FR-019 policy encoded (child-view language); see CONTEXT / MDAP §6 |
| tci/components/c11_child_views_privacy/module_009_01.py | MODULE-009-01 | EPIC-009 | Child status view contract | Contract functions (stub) | Yes — child privacy |
| tci/templates/module_009_01.html | MODULE-009-01 | EPIC-009 | Server-rendered UI stub for child status view | Template stub | Yes — child privacy |
| tci/components/c11_child_views_privacy/module_009_02.py | MODULE-009-02 | EPIC-009 | Default privacy filter contract | Contract functions | No — FR-019 child-view display hook; see CONTEXT / MDAP §6 |
| tci/components/c11_child_views_privacy/module_009_03.py | MODULE-009-03 | EPIC-009 | Optional visibility configuration contract (deferred) | Contract functions (stub) | Yes — privacy config |
| tests/tci/components/c01_identity_household/test_module_001_01.py | MODULE-001-01 | EPIC-001 | Unit tests for MODULE-001-01 acceptance criteria | N/A | No |
| tests/tci/components/c01_identity_household/test_module_001_02.py | MODULE-001-02 | EPIC-001 | Unit tests for MODULE-001-02 acceptance criteria | N/A | No |
| tests/tci/components/c01_identity_household/test_module_001_03.py | MODULE-001-03 | EPIC-001 | Unit tests for MODULE-001-03 acceptance criteria | N/A | No |
| tests/tci/components/c02_scheduling_calendar/test_module_002_01.py | MODULE-002-01 | EPIC-002 | Unit tests for MODULE-002-01 acceptance criteria | N/A | No |
| tests/tci/components/c02_scheduling_calendar/test_module_002_02.py | MODULE-002-02 | EPIC-002 | Unit tests for MODULE-002-02 acceptance criteria | N/A | No |
| tests/tci/components/c02_scheduling_calendar/test_module_002_03.py | MODULE-002-03 | EPIC-002 | Unit tests for MODULE-002-03 acceptance criteria | N/A | No |
| tests/tci/components/c03_time_balance_consumption/test_module_003_01.py | MODULE-003-01 | EPIC-003 | Unit tests for MODULE-003-01 acceptance criteria | N/A | No |
| tests/tci/components/c03_time_balance_consumption/test_module_003_02.py | MODULE-003-02 | EPIC-003 | Unit tests for MODULE-003-02 acceptance criteria | N/A | No |
| tests/tci/components/c03_time_balance_consumption/test_module_003_03.py | MODULE-003-03 | EPIC-003 | Unit tests for MODULE-003-03 acceptance criteria | N/A | No |
| tests/tci/components/c04_sessions_stop_state/test_module_004_01.py | MODULE-004-01 | EPIC-004 | Unit tests for MODULE-004-01 acceptance criteria | N/A | No |
| tests/tci/components/c04_sessions_stop_state/test_module_004_02.py | MODULE-004-02 | EPIC-004 | Unit tests for MODULE-004-02 acceptance criteria | N/A | No |
| tests/tci/components/c04_sessions_stop_state/test_module_004_03.py | MODULE-004-03 | EPIC-004 | Unit tests for MODULE-004-03 acceptance criteria | N/A | No |
| tests/tci/components/c04_sessions_stop_state/test_module_004_04.py | MODULE-004-04 | EPIC-004 | Unit tests for MODULE-004-04 acceptance criteria | N/A | No |
| tests/tci/components/c05_requests_cases_decisions/test_module_005_01.py | MODULE-005-01 | EPIC-005 | Unit tests for MODULE-005-01 acceptance criteria | N/A | No |
| tests/tci/components/c05_requests_cases_decisions/test_module_005_02.py | MODULE-005-02 | EPIC-005 | Unit tests for MODULE-005-02 acceptance criteria | N/A | No |
| tests/tci/components/c05_requests_cases_decisions/test_module_005_03.py | MODULE-005-03 | EPIC-005 | Unit tests for MODULE-005-03 acceptance criteria | N/A | No |
| tests/tci/components/c05_requests_cases_decisions/test_module_005_04.py | MODULE-005-04 | EPIC-005 | Unit tests for MODULE-005-04 acceptance criteria | N/A | No |
| tests/tci/components/c06_judge_system/test_module_006_01.py | MODULE-006-01 | EPIC-006 | Unit tests for MODULE-006-01 acceptance criteria | N/A | No |
| tests/tci/components/c06_judge_system/test_module_006_02.py | MODULE-006-02 | EPIC-006 | Unit tests for MODULE-006-02 acceptance criteria | N/A | No |
| tests/tci/components/c06_judge_system/test_module_006_03.py | MODULE-006-03 | EPIC-006 | Unit tests for MODULE-006-03 acceptance criteria | N/A | No |
| tests/tci/components/c06_judge_system/test_module_006_04.py | MODULE-006-04 | EPIC-006 | Unit tests for MODULE-006-04 acceptance criteria | N/A | No |
| tests/tci/components/c07_governance_rules_authority/test_module_010_01.py | MODULE-010-01 | EPIC-010 | Unit tests for MODULE-010-01 acceptance criteria | N/A | No |
| tests/tci/components/c07_governance_rules_authority/test_module_010_02.py | MODULE-010-02 | EPIC-010 | Unit tests for MODULE-010-02 acceptance criteria | N/A | No |
| tests/tci/components/c07_governance_rules_authority/test_module_010_03.py | MODULE-010-03 | EPIC-010 | Unit tests for MODULE-010-03 acceptance criteria | N/A | No |
| tests/tci/components/c07_governance_rules_authority/test_module_010_04.py | MODULE-010-04 | EPIC-010 | Unit tests for MODULE-010-04 acceptance criteria | N/A | No |
| tests/tci/components/c08_commands/test_module_007_01.py | MODULE-007-01 | EPIC-007 | Unit tests for MODULE-007-01 acceptance criteria | N/A | No |
| tests/tci/components/c08_commands/test_module_007_02.py | MODULE-007-02 | EPIC-007 | Unit tests for MODULE-007-02 acceptance criteria | N/A | No |
| tests/tci/components/c08_commands/test_module_007_03.py | MODULE-007-03 | EPIC-007 | Unit tests for MODULE-007-03 acceptance criteria | N/A | No |
| tests/tci/components/c08_commands/test_module_007_04.py | MODULE-007-04 | EPIC-007 | Unit tests for MODULE-007-04 acceptance criteria | N/A | No |
| tests/tci/components/c09_history_audit/test_module_008_01.py | MODULE-008-01 | EPIC-008 | Unit tests for MODULE-008-01 acceptance criteria | N/A | No |
| tests/tci/components/c09_history_audit/test_module_008_03.py | MODULE-008-03 | EPIC-008 | Unit tests for MODULE-008-03 acceptance criteria | N/A | No |
| tests/tci/components/c09_history_audit/test_module_008_04.py | MODULE-008-04 | EPIC-008 | Unit tests for MODULE-008-04 acceptance criteria | N/A | No |
| tests/tci/components/c09_history_audit/test_module_008_05.py | MODULE-008-05 | EPIC-008 | Unit tests for MODULE-008-05 acceptance criteria | N/A | No |
| tests/tci/components/c09_history_audit/test_module_008_06.py | MODULE-008-06 | EPIC-008 | Unit tests for MODULE-008-06 acceptance criteria | N/A | No |
| tests/tci/components/c10_observations/test_module_008_02.py | MODULE-008-02 | EPIC-008 | Unit tests for MODULE-008-02 acceptance criteria | N/A | No |
| tests/tci/components/c11_child_views_privacy/test_module_009_01.py | MODULE-009-01 | EPIC-009 | Unit tests for MODULE-009-01 acceptance criteria | N/A | No |
| tests/tci/components/c11_child_views_privacy/test_module_009_02.py | MODULE-009-02 | EPIC-009 | Unit tests for MODULE-009-02 acceptance criteria | N/A | No |
| tests/tci/components/c11_child_views_privacy/test_module_009_03.py | MODULE-009-03 | EPIC-009 | Unit tests for MODULE-009-03 acceptance criteria | N/A | No |

---

### 6. Entry Points
Application entry points (Django):
- **File:** `manage.py`  
  **Role:** developer/operator entry point for running the server, migrations, tests (no implementation in this phase)
- **File:** `tci/urls.py`  
  **Role:** URL routing boundary; connects server-rendered endpoints to module-owned view stubs
- **File:** `tci/settings.py`  
  **Role:** configuration boundary (SQLite initially; templates configuration; installed apps)
- **File:** `tci/wsgi.py` and `tci/asgi.py`  
  **Role:** runtime entry points for WSGI/ASGI environments

---

### 7. Files Flagged for Human Review
These files are security-/authority-/privacy-/Judge-sensitive or explicitly high-risk in MDAP/Architecture and require human sign-off before implementation.

| File Path | Module ID | Reason | Required Expertise | Acceptance Criteria to Validate |
| --- | --- | --- | --- | --- |
| tci/components/c07_governance_rules_authority/module_010_02.py | MODULE-010-02 | Authority enforcement (mother final; father proxy) | Domain owner | US-010-04, US-010-07 |
| tci/components/c06_judge_system/module_006_02.py | MODULE-006-02 | Judge evaluation envelope; FR-101 policy encoded (mother-only detail) | Domain owner | US-006-03, US-006-05 |
| tci/components/c06_judge_system/module_006_04.py | MODULE-006-04 | No autonomous execution; approval gating | Domain owner | US-006-04 |
| tci/components/c08_commands/module_007_02.py | MODULE-007-02 | High-risk routing; prevents unsafe execution | Domain owner | US-007-05 |
| tci/components/c10_observations/module_008_02.py | MODULE-008-02 | FR-019 child-view language policy (encoded) | Stakeholders | US-008-02 |
| tci/components/c11_child_views_privacy/module_009_02.py | MODULE-009-02 | Child privacy + FR-019 display hook | Stakeholders | US-009-02 |
| tci/components/c06_judge_system/module_006_03.py | MODULE-006-03 | Summary storage; FR-101 mother-only field | Stakeholders | US-006-07 |
| tci/settings.py | (config) | Security/config boundary; secret handling | Engineer | NFR-007 constraints; `.env` handling |

---

### 8. Test Strategy
Unit tests (mirrored source structure):
- For every MDAP module primary file `tci/components/**/module_<epic3>_<module2>.py`, there is a mirrored test file `tests/tci/components/**/test_module_<epic3>_<module2>.py`.
- Unit tests must assert the **binary acceptance criteria** copied into each file header (Epic-first, PRD fallback).

Integration tests:
- Not created in this phase to avoid introducing untraced cross-module artifacts beyond the prompt’s minimum. If needed, add under `tests/integration/` as explicitly marked “(integration)” files in a future revision of this folder-structure output.

---

## File Stub Headers (Mandatory Format; Stubs Only)
All module stub files, template stubs, and test stubs must include the mandatory header format from `Plan/05_FolderSutructure/Folder_Prompt.md`.

Header replication rules (deterministic):
- For `tests/.../test_module_<epic3>_<module2>.py`, copy the same MODULE/EPIC/RESPONSIBILITY/ACCEPTANCE_CRITERIA as the corresponding module stub, and set EXPORTS to `N/A`.
- For `tci/templates/module_<epic3>_<module2>.html`, use Django template comment syntax `{# ... #}` with the same MODULE/EPIC/RESPONSIBILITY/ACCEPTANCE_CRITERIA as the corresponding module stub.

### Stub: `tci/components/c04_sessions_stop_state/module_004_01.py`
```
FILE: tci/components/c04_sessions_stop_state/module_004_01.py
MODULE: MODULE-004-01 — Session Request Classification (Normal vs Exceptional)
EPIC: EPIC-004 — Session Governance
RESPONSIBILITY: Classify session requests deterministically as normal vs exceptional using schedule/day status, available time, and allowed hours (9:00 AM–9:00 PM).
EXPORTS: classify_session_request(...)
DEPENDS_ON: MODULE-002-03; MODULE-003-01
ACCEPTANCE_CRITERIA:
  - [ ] A session request is auto-approved only when (a) scheduled day, (b) sufficient available time, and (c) start time within 9:00 AM–9:00 PM (FR-014).
  - [ ] Any session request that violates at least one of the exceptional conditions is flagged exceptional and routed to the Judge (FR-015).
HUMAN_REVIEW: No
```

### Stub: `tci/components/c05_requests_cases_decisions/module_005_04.py`
```
FILE: tci/components/c05_requests_cases_decisions/module_005_04.py
MODULE: MODULE-005-04 — Final Decision Recording + Manual Escalation Control
EPIC: EPIC-005 — Child Time Requests & Case Management
RESPONSIBILITY: Record final decisions for requests/cases with required fields/linkage, and enforce that denied requests do not auto-escalate unless explicitly escalated by an admin.
EXPORTS: record_decision(...); escalate_denied_request(...)
DEPENDS_ON: MODULE-005-02; MODULE-010-02; MODULE-008-01
ACCEPTANCE_CRITERIA:
  - [ ] Final decision records include state (approved/denied/modified), final actor identity, decision summary, and timestamp (FR-037).
  - [ ] Denying a time request records a final denial without automatically creating a case (FR-118).
HUMAN_REVIEW: Yes — authority/decision integrity
```

Note:
- All other module stubs must follow the same header format and use acceptance criteria from their mapped user stories in `Plan/02_EPIC/EPIC.md` (Epic-first; PRD fallback only when needed).

---

## [CONTEXT.MD_UPDATE]
```
[CONTEXT.MD_UPDATE]
## File Structure Complete (v1.1)

### Architecture Pattern: Modular Monolith (Django; server-rendered UI; SQLite initially)

### Components and File Organization:
- C-01 Identity & Household Boundary: tci/components/c01_identity_household/ → MODULE-001-01..03
- C-02 Scheduling & Calendar Semantics: tci/components/c02_scheduling_calendar/ → MODULE-002-01..03
- C-03 Time Balance & Consumption: tci/components/c03_time_balance_consumption/ → MODULE-003-01..03
- C-04 Sessions & Stop-State Governance: tci/components/c04_sessions_stop_state/ → MODULE-004-01..04
- C-05 Requests, Cases, Decisions: tci/components/c05_requests_cases_decisions/ → MODULE-005-01..04
- C-06 Judge System: tci/components/c06_judge_system/ → MODULE-006-01..04
- C-07 Governance: tci/components/c07_governance_rules_authority/ → MODULE-010-01..04
- C-08 Commands: tci/components/c08_commands/ → MODULE-007-01..04
- C-09 History & Audit Trail: tci/components/c09_history_audit/ → MODULE-008-01, MODULE-008-03..06
- C-10 Observations: tci/components/c10_observations/ → MODULE-008-02
- C-11 Child Views & Privacy: tci/components/c11_child_views_privacy/ → MODULE-009-01..03

### File creation note (document vs implementation)
- This document **does not itself create any files** (planning artifact only).

### Planned file count for implementation scaffolding
- Module stub files: 38
- Unit test stub files: 38
- Template stub files (Interface-typed modules): 7
- Configuration/entry-point/repo metadata/package marker files: manage.py + tci/{settings,urls,wsgi,asgi}.py + .env.example + .gitignore + requirements.txt + README.md + required __init__.py package markers

### Files Flagged for Human Review:
- MODULE-010-02, MODULE-006-04, MODULE-007-02 (authority / autonomous execution / routing — primary safety review)
- MODULE-006-02, MODULE-006-03, MODULE-008-02, MODULE-009-02 (FR-019 / FR-101 **policy encoded** in TCI + CONTEXT; review for **enforcement wiring** and PRD alignment, not open policy intent)

### Entry Points:
- manage.py (Django management entry point)
- tci/urls.py (routing)
- tci/settings.py (config)

### Next Phase: Implementation
Developers implement stubs per module headers and acceptance criteria.
FR-019 and FR-101 are documented in `Plan/CONTEXT.md` and modules per MDAP §6; do not contradict them without a new stakeholder decision or formal PRD update.

[/CONTEXT.MD_UPDATE]
```

```
[CONTEXT.MD_UPDATE]
## MDAP Module Registry

### EPIC-001 Modules:
- MODULE-001-01: Household Boundary & Record Association | Type: Domain Logic | Domain: Identity
- MODULE-001-02: Role Model (Mother/Father/Child) + Permission Predicates | Type: Domain Logic | Domain: Identity
- MODULE-001-03: Child Profile Management | Type: Domain Logic / Interface | Domain: Identity

### EPIC-002 Modules:
- MODULE-002-01: Weekly Schedule Definition (Mon–Sun, HH:MM) | Type: Domain Logic | Domain: Scheduling
- MODULE-002-02: Schedule Replication / Active Pattern | Type: Domain Logic | Domain: Scheduling
- MODULE-002-03: Day Resolution + Within-Week Carryover Semantics | Type: Domain Logic | Domain: Scheduling

### EPIC-003 Modules:
- MODULE-003-01: Time Balance View Model (Allowed vs Consumed, HH:MM) | Type: Domain Logic / Interface | Domain: Time Balance
- MODULE-003-02: Session Consumption Ledger Semantics (1:1, 10-minute updates, retroactive start) | Type: Domain Logic | Domain: Time Balance
- MODULE-003-03: Manual Adjustments + Negative Balance + Weekly Debt Reset Semantics | Type: Domain Logic | Domain: Time Balance

### EPIC-004 Modules:
- MODULE-004-01: Session Request Classification (Normal vs Exceptional) | Type: Domain Logic | Domain: Sessions
- MODULE-004-02: Session Lifecycle (Start/Stop) Contract | Type: Domain Logic | Domain: Sessions
- MODULE-004-03: Administrative Stop-State Enforcement | Type: Domain Logic | Domain: Sessions
- MODULE-004-04: Action Risk Classification Surface (Session-Related) | Type: Utility | Domain: Sessions

### EPIC-005 Modules:
- MODULE-005-01: Child Time Request Intake + Admin Review Queue Contract | Type: Domain Logic / Interface | Domain: Requests/Cases
- MODULE-005-02: Judge Evaluation Trigger + Linkage (Requests/Cases) | Type: Integration | Domain: Requests/Cases
- MODULE-005-03: Case Construction + Submission Contract (Admin) | Type: Domain Logic / Interface | Domain: Requests/Cases
- MODULE-005-04: Final Decision Recording + Manual Escalation Control | Type: Domain Logic | Domain: Requests/Cases

### EPIC-006 Modules:
- MODULE-006-01: Judge Input Assembly Contract (Seven Data Categories) | Type: Integration | Domain: Judge
- MODULE-006-02: Judge Evaluation Envelope (Recommendation + Optional Proposed Action) | Type: Domain Logic | Domain: Judge
- MODULE-006-03: Judge Summary Storage + Linkage Contract | Type: Domain Logic | Domain: Judge
- MODULE-006-04: No-Autonomous-Execution Guard (Mother Approval Required) | Type: Utility | Domain: Judge

### EPIC-007 Modules:
- MODULE-007-01: Command Intake Envelope (Voice + Direct) | Type: Interface | Domain: Commands
- MODULE-007-02: Supported Command Type Mapping + Routing Contract | Type: Domain Logic | Domain: Commands
- MODULE-007-03: Clarification Contract (Unsupported/Ambiguous) | Type: Utility | Domain: Commands
- MODULE-007-04: Intent Confirmation Contract (High-Impact vs Low-Risk) | Type: Utility | Domain: Commands

### EPIC-008 Modules:
- MODULE-008-01: Record Type Taxonomy Contract | Type: Utility | Domain: History
- MODULE-008-02: Observation Logging Contract (Admin + Child; Free Text; Positive/Negative) | Type: Domain Logic | Domain: Observations
- MODULE-008-03: Command History Logging Contract | Type: Domain Logic | Domain: History
- MODULE-008-04: Time Change Logging Contract | Type: Domain Logic | Domain: History
- MODULE-008-05: Final Decision Logging Contract + Origin Linkage | Type: Domain Logic | Domain: History
- MODULE-008-06: Admin Child History View Contract (Across Record Types) | Type: Interface | Domain: History

### EPIC-009 Modules:
- MODULE-009-01: Child Status View Contract (Balance/Schedule/Requests/Decision Summaries) | Type: Interface | Domain: Child Views
- MODULE-009-02: Default Privacy Filter (Hide Raw Admin Observations) | Type: Domain Logic | Domain: Child Views
- MODULE-009-03: Optional Visibility Configuration Contract (Deferred Capability) | Type: Utility | Domain: Child Views

### EPIC-010 Modules:
- MODULE-010-01: Household Rules Registry + Retrieval Contract | Type: Domain Logic | Domain: Governance
- MODULE-010-02: Approval Gate + Authority Enforcement Contract (Mother Final, Father Proxy) | Type: Domain Logic | Domain: Governance
- MODULE-010-03: Low-Risk Auto-Execution Eligibility Contract | Type: Utility | Domain: Governance
- MODULE-010-04: Decision Reversal Contract (Immutable History Preserved) | Type: Domain Logic | Domain: Governance

[/CONTEXT.MD_UPDATE]
```

```
[8A_IMPLEMENTATION_READY]

### Structure Complete: Ready for Implementation (v1.1)

Total Modules: 38
Planned implementation scaffolding: 38 module stubs + 38 unit test stubs + minimal Django entry/config/repo metadata/package marker stubs + 7 template stubs (for Interface-typed modules)
High-Risk Files: 7 module files (plus config boundary) requiring sign-off before implementation

### Implementation Sequence:

PHASE 1 — High-Risk / Safety Boundaries (HUMAN REVIEW REQUIRED FIRST)
1. MODULE-010-02 (authority enforcement)
2. MODULE-006-02 (Judge evaluation envelope) — FR-101 policy encoded; verify mother-only extended detail
3. MODULE-006-04 (no autonomous execution guard)
4. MODULE-007-02 (command routing)
5. MODULE-008-02 (observations) — FR-019 policy encoded; implement child-view filter engine
6. MODULE-009-02 (privacy filter) — FR-019 display path; wire `fr019_text_for_child_observation_display`
7. MODULE-006-03 (Judge summary storage/linkage) — persist `mother_only_reasoning_detail`

PHASE 2 — Core Time Model
1. MODULE-001-01..03
2. MODULE-002-01..03
3. MODULE-003-01..03
4. MODULE-004-01..03

PHASE 3 — Requests/Cases + History Surfaces
1. MODULE-005-01..04
2. MODULE-008-01, MODULE-008-03..06

PHASE 4 — Child Views + Optional Deferred Capability
1. MODULE-009-01
2. MODULE-009-03 (deferred/optional; keep default privacy behavior per FR-039/FR-040)

PHASE 5 — Tests
1. Unit tests for all modules (mirrored `tests/` tree)
2. Add integration tests only if explicitly needed and kept non-speculative

### Per-File Implementation Checklist:
- [ ] Read file header (responsibility, exports, dependencies)
- [ ] Implement the smallest stubbed contract that supports acceptance criteria
- [ ] Write tests that assert acceptance criteria
- [ ] Implement FR-019 / FR-101 per `Plan/CONTEXT.md` `implementation_stakeholder_resolutions` (do not diverge without stakeholder/PRD change)
- [ ] Human review for all flagged files before enabling state-changing flows

[/8A_IMPLEMENTATION_READY]
```
