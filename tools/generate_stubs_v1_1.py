import os
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PLAN = ROOT / "Plan"
STRUCTURE_MD = PLAN / "05_FolderSutructure" / "Folder_Structure_v1_1.md"
EPIC_MD = PLAN / "02_EPIC" / "EPIC.md"
CHUNK_B = PLAN / "03_MDAP" / "03_MDAP_CHUNK_B_SESSIONS.md"
CHUNK_C = PLAN / "03_MDAP" / "04_MDAP_CHUNK_C_JUDGE.md"
CHUNK_D = PLAN / "03_MDAP" / "05_MDAP_CHUNK_D_INTERFACE.md"


HEADER_FMT = """FILE: {file}
MODULE: {module_id} — {module_name}
EPIC: {epic_id} — {epic_name}
RESPONSIBILITY: {responsibility}
EXPORTS: {exports}
DEPENDS_ON: {depends_on}
ACCEPTANCE_CRITERIA:
{ac_lines}
HUMAN_REVIEW: {human_review}
"""


EPIC_NAMES = {
    "EPIC-004": "Session Governance",
    "EPIC-005": "Child Time Requests & Case Management",
    "EPIC-006": "The Judge System",
    "EPIC-007": "Voice & Direct Command Interface",
    "EPIC-008": "Observations & History",
    "EPIC-009": "Child Views & Privacy",
    "EPIC-010": "Rules, Decisions & Parent Authority",
}


HIGH_RISK_REASONS = {
    "MODULE-010-02": "Yes — Authority enforcement (mother final; father proxy)",
    "MODULE-006-02": "Yes — Judge evaluation envelope; FR-101 boundary",
    "MODULE-006-04": "Yes — No autonomous execution; approval gating",
    "MODULE-007-02": "Yes — High-risk routing; prevents unsafe execution",
    "MODULE-008-02": "Yes — FR-019 content filtering boundary",
    "MODULE-009-02": "Yes — Child privacy filter impacted by FR-019",
    "MODULE-006-03": "Yes — Summary storage fields; FR-101 boundary",
}


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def parse_epic_acceptance_criteria(epic_text: str) -> dict[str, list[str]]:
    """
    Returns { "US-XXX-YY": ["[ ] ...", ...] }
    """
    out: dict[str, list[str]] = {}
    # Split by user story headers
    # We keep it simple and robust: find each "### US-xxx-yy" block and collect AC bullets.
    for m in re.finditer(r"^###\s+(US-\d{3}-\d{2}):.*$", epic_text, flags=re.MULTILINE):
        us_id = m.group(1)
        start = m.start()
        # end at next US header or next Epic header
        m2 = re.search(r"^###\s+US-\d{3}-\d{2}:|^##\s+EPIC-\d{3}:", epic_text[m.end():], flags=re.MULTILINE)
        end = (m.end() + m2.start()) if m2 else len(epic_text)
        block = epic_text[start:end]
        ac_block_m = re.search(r"-\s+Acceptance Criteria:\s*(?P<body>[\s\S]*?)(?:\n- References:|\n###\s+US-|\n##\s+EPIC-|\Z)", block)
        if not ac_block_m:
            continue
        body = ac_block_m.group("body")
        ac_lines = []
        for line in body.splitlines():
            line = line.rstrip()
            # Accept either "  - [ ]" or "- [ ]" indentation patterns
            if re.match(r"^\s*-\s+\[\s\]\s+", line):
                ac_lines.append(re.sub(r"^\s*-\s+", "", line))
        if ac_lines:
            out[us_id] = ac_lines
    return out


def parse_module_tables(*chunk_texts: str) -> dict[str, dict]:
    """
    Pulls module metadata from the MDAP chunk module tables.
    Returns {MODULE-EEE-MM: {module_name, epic_id, responsibility, user_stories[], exports[], depends_on_module_ids[]}}
    """
    combined = "\n".join(chunk_texts)
    modules: dict[str, dict] = {}

    # Each module starts with "### MODULE-EEE-MM: Name"
    for m in re.finditer(r"^###\s+(MODULE-\d{3}-\d{2}):\s+(.+?)\s*$", combined, flags=re.MULTILINE):
        module_id = m.group(1)
        module_name = m.group(2).strip()
        start = m.start()
        m2 = re.search(r"^###\s+MODULE-\d{3}-\d{2}:", combined[m.end():], flags=re.MULTILINE)
        end = (m.end() + m2.start()) if m2 else len(combined)
        block = combined[start:end]

        # Epic line appears earlier in chunk sections; infer by nearest "##" section header:
        # We'll use heuristics based on module id ranges and known chunk groupings.
        epic_id = None
        prefix = int(module_id.split("-")[1])
        if prefix == 4:
            epic_id = "EPIC-004"
        elif prefix == 5:
            epic_id = "EPIC-005"
        elif prefix == 6:
            epic_id = "EPIC-006"
        elif prefix == 7:
            epic_id = "EPIC-007"
        elif prefix == 8:
            epic_id = "EPIC-008"
        elif prefix == 9:
            epic_id = "EPIC-009"
        elif prefix == 10:
            epic_id = "EPIC-010"

        def table_value(field: str) -> str | None:
            mm = re.search(rf"^\|\s*{re.escape(field)}\s*\|\s*(.*?)\s*\|$", block, flags=re.MULTILINE)
            return mm.group(1).strip() if mm else None

        responsibility = table_value("Responsibility") or "TBD (blocked: missing module definition source)"
        user_stories_raw = table_value("User Stories") or ""
        user_stories = [s.strip() for s in user_stories_raw.split(",") if s.strip()]

        public_interface = table_value("Public Interface") or ""
        exports = []
        # Heuristic: look for "Inputs:" functions in public interface or earlier examples in chunk docs
        for fn in re.findall(r"\b([a-z_][a-z0-9_]*)\s*\(", public_interface):
            if fn not in exports:
                exports.append(fn)
        if not exports:
            # fallback based on module id
            exports = ["(stub)"]

        depends_on = sorted(set(re.findall(r"MODULE-\d{3}-\d{2}", block)))
        # Remove self
        depends_on = [d for d in depends_on if d != module_id]

        modules[module_id] = {
            "module_id": module_id,
            "module_name": module_name,
            "epic_id": epic_id or "(unknown)",
            "responsibility": responsibility,
            "user_stories": user_stories,
            "exports": exports,
            "depends_on": depends_on,
        }
    return modules


def iter_structure_paths(structure_text: str) -> list[tuple[str, str]]:
    """
    Parse File Manifest table rows: | path | module_id | epic_id | ...
    Returns list of (path, module_id)
    """
    out: list[tuple[str, str]] = []
    in_manifest = False
    for line in structure_text.splitlines():
        if line.strip() == "### 5. File Manifest":
            in_manifest = True
            continue
        if in_manifest and line.startswith("### "):
            break
        if not in_manifest:
            continue
        if not line.startswith("| "):
            continue
        cols = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cols) < 2:
            continue
        file_path, module_id = cols[0], cols[1]
        if file_path == "File Path" or file_path.startswith("---"):
            continue
        out.append((file_path, module_id))
    return out


def ensure_dir(path: Path):
    path.mkdir(parents=True, exist_ok=True)


def file_is_nonempty(path: Path) -> bool:
    return path.exists() and path.stat().st_size > 0


def write_if_missing_or_empty(path: Path, content: str) -> str:
    """
    Returns: created / populated / skipped_nonempty / skipped_missing_content
    """
    if path.exists():
        if file_is_nonempty(path):
            return "skipped_nonempty"
        path.write_text(content, encoding="utf-8")
        return "populated_empty"
    ensure_dir(path.parent)
    path.write_text(content, encoding="utf-8")
    return "created"


def python_module_stub(module_meta: dict, rel_path: str) -> str:
    module_id = module_meta["module_id"]
    module_name = module_meta["module_name"]
    epic_id = module_meta["epic_id"]
    epic_name = EPIC_NAMES.get(epic_id, "(see EPIC.md)")
    responsibility = module_meta["responsibility"]
    exports = ", ".join(module_meta["exports"])
    depends_on = "; ".join(module_meta["depends_on"]) if module_meta["depends_on"] else "None"
    human_review = HIGH_RISK_REASONS.get(module_id, "No")
    ac = module_meta.get("acceptance_criteria", [])
    ac_lines = "\n".join([f"  - {x}" for x in ac]) if ac else "  - [ ] TBD (blocked: acceptance criteria source mapping missing)"
    header = HEADER_FMT.format(
        file=rel_path,
        module_id=module_id,
        module_name=module_name,
        epic_id=epic_id,
        epic_name=epic_name,
        responsibility=responsibility,
        exports=exports,
        depends_on=depends_on,
        ac_lines=ac_lines,
        human_review=human_review,
    )
    return (
        '"""\n' + header + '"""\n\n'
        "from __future__ import annotations\n\n"
        "from typing import Any\n\n\n"
        "# Stub-only module. No business logic in this phase.\n\n"
        "def not_implemented(*args: Any, **kwargs: Any) -> None:\n"
        "    raise NotImplementedError(\"Stub only\")\n"
    )


def python_test_stub(module_meta: dict, rel_path: str) -> str:
    module_id = module_meta["module_id"]
    module_name = module_meta["module_name"]
    epic_id = module_meta["epic_id"]
    epic_name = EPIC_NAMES.get(epic_id, "(see EPIC.md)")
    responsibility = f"Unit test scaffolding placeholders for {module_id} acceptance criteria"
    exports = "N/A"
    depends_on = module_id
    human_review = "No"
    ac = module_meta.get("acceptance_criteria", [])
    ac_lines = "\n".join([f"  - {x}" for x in ac]) if ac else "  - [ ] TBD (blocked: acceptance criteria source mapping missing)"
    header = HEADER_FMT.format(
        file=rel_path,
        module_id=module_id,
        module_name=module_name,
        epic_id=epic_id,
        epic_name=epic_name,
        responsibility=responsibility,
        exports=exports,
        depends_on=depends_on,
        ac_lines=ac_lines,
        human_review=human_review,
    )
    return (
        '"""\n' + header + '"""\n\n'
        "import unittest\n\n\n"
        f"class Test_{module_id.replace('-', '_')}(unittest.TestCase):\n"
        "    def test_acceptance_criteria_placeholders(self) -> None:\n"
        "        self.skipTest(\"Stub only: implement acceptance-criteria tests in implementation phase\")\n"
    )


def template_stub(module_meta: dict, rel_path: str) -> str:
    module_id = module_meta["module_id"]
    module_name = module_meta["module_name"]
    epic_id = module_meta["epic_id"]
    epic_name = EPIC_NAMES.get(epic_id, "(see EPIC.md)")
    responsibility = f"Server-rendered UI template stub for {module_id}"
    exports = "Template stub"
    depends_on = module_id
    human_review = HIGH_RISK_REASONS.get(module_id, "No")
    ac = module_meta.get("acceptance_criteria", [])
    ac_lines = "\n".join([f"  - {x}" for x in ac]) if ac else "  - [ ] TBD (blocked: acceptance criteria source mapping missing)"
    header = HEADER_FMT.format(
        file=rel_path,
        module_id=module_id,
        module_name=module_name,
        epic_id=epic_id,
        epic_name=epic_name,
        responsibility=responsibility,
        exports=exports,
        depends_on=depends_on,
        ac_lines=ac_lines,
        human_review=human_review,
    )
    return (
        "{#\n" + header + "#}\n\n"
        f"<div>\n  <h1>{module_id}: {module_name}</h1>\n  <p>Stub template only (no UI implementation in this phase).</p>\n</div>\n"
    )


def main() -> int:
    structure_text = read_text(STRUCTURE_MD)
    manifest_paths = iter_structure_paths(structure_text)

    epic_text = read_text(EPIC_MD)
    us_to_ac = parse_epic_acceptance_criteria(epic_text)

    modules = parse_module_tables(read_text(CHUNK_B), read_text(CHUNK_C), read_text(CHUNK_D))

    # Build module_id -> acceptance criteria list via module user story list
    for mid, meta in modules.items():
        ac: list[str] = []
        for us_id in meta["user_stories"]:
            ac.extend(us_to_ac.get(us_id, []))
        # Deduplicate, preserve order
        seen = set()
        ac_dedup = []
        for item in ac:
            if item not in seen:
                seen.add(item)
                ac_dedup.append(item)
        meta["acceptance_criteria"] = ac_dedup

    report = {
        "folders_created": set(),
        "files_created": [],
        "files_populated_empty": [],
        "files_skipped_nonempty": [],
        "blocked": [],
    }

    # Ensure non-module root files exist with minimal safe stubs
    non_module_files = {
        ".gitignore": "# Stub project ignores\n.env\n*.sqlite3\n__pycache__/\n*.pyc\n.venv/\n",
        ".env.example": "DJANGO_SECRET_KEY=stub-only-not-for-production\nDJANGO_DEBUG=1\n",
        "requirements.txt": "Django\n",
        "README.md": "# PCI / TCI\n\nStub-only scaffolding generated from planning artifacts.\n",
        "manage.py": (
            '"""\n'
            "FILE: manage.py\n"
            "MODULE: (entry point) — Django management entry point\n"
            "EPIC: (N/A) — (N/A)\n"
            "RESPONSIBILITY: Provide the Django command-line entry point.\n"
            "EXPORTS: N/A\n"
            "DEPENDS_ON: (config)\n"
            "ACCEPTANCE_CRITERIA:\n"
            "  - [ ] Stub-only file; no business logic.\n"
            "HUMAN_REVIEW: No\n"
            '"""\n\n'
            "import os\nimport sys\n\n\n"
            "def main() -> None:\n"
            "    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'tci.settings')\n"
            "    try:\n"
            "        from django.core.management import execute_from_command_line\n"
            "    except ImportError as exc:\n"
            "        raise ImportError('Django is required to run this project') from exc\n"
            "    execute_from_command_line(sys.argv)\n\n\n"
            "if __name__ == '__main__':\n"
            "    main()\n"
        ),
        "tci/__init__.py": "",
        "tci/asgi.py": (
            '"""\n'
            "FILE: tci/asgi.py\n"
            "MODULE: (entry point) — ASGI entry point\n"
            "EPIC: (N/A) — (N/A)\n"
            "RESPONSIBILITY: Provide ASGI application entry point.\n"
            "EXPORTS: application\n"
            "DEPENDS_ON: tci/settings.py\n"
            "ACCEPTANCE_CRITERIA:\n"
            "  - [ ] Stub-only file; no business logic.\n"
            "HUMAN_REVIEW: No\n"
            '"""\n\n'
            "import os\nfrom django.core.asgi import get_asgi_application\n\n"
            "os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'tci.settings')\n"
            "application = get_asgi_application()\n"
        ),
        "tci/wsgi.py": (
            '"""\n'
            "FILE: tci/wsgi.py\n"
            "MODULE: (entry point) — WSGI entry point\n"
            "EPIC: (N/A) — (N/A)\n"
            "RESPONSIBILITY: Provide WSGI application entry point.\n"
            "EXPORTS: application\n"
            "DEPENDS_ON: tci/settings.py\n"
            "ACCEPTANCE_CRITERIA:\n"
            "  - [ ] Stub-only file; no business logic.\n"
            "HUMAN_REVIEW: No\n"
            '"""\n\n'
            "import os\nfrom django.core.wsgi import get_wsgi_application\n\n"
            "os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'tci.settings')\n"
            "application = get_wsgi_application()\n"
        ),
        "tci/urls.py": (
            '"""\n'
            "FILE: tci/urls.py\n"
            "MODULE: (entry point) — URL routing boundary\n"
            "EPIC: (N/A) — (N/A)\n"
            "RESPONSIBILITY: Route HTTP URLs to server-rendered module view stubs.\n"
            "EXPORTS: urlpatterns\n"
            "DEPENDS_ON: (shared)\n"
            "ACCEPTANCE_CRITERIA:\n"
            "  - [ ] Stub-only file; no business logic.\n"
            "HUMAN_REVIEW: Yes — boundary routing\n"
            '"""\n\n'
            "from django.urls import path\n\n"
            "urlpatterns = [\n"
            "    # Stub-only: add routes in implementation phase.\n"
            "]\n"
        ),
        "tci/settings.py": (
            '"""\n'
            "FILE: tci/settings.py\n"
            "MODULE: (config) — Django settings\n"
            "EPIC: (N/A) — (N/A)\n"
            "RESPONSIBILITY: Provide minimal Django settings for local modular monolith + SQLite.\n"
            "EXPORTS: settings\n"
            "DEPENDS_ON: .env (runtime)\n"
            "ACCEPTANCE_CRITERIA:\n"
            "  - [ ] Stub-only file; no business logic.\n"
            "HUMAN_REVIEW: Yes — config safety\n"
            '"""\n\n'
            "from pathlib import Path\n"
            "import os\n\n"
            "BASE_DIR = Path(__file__).resolve().parent.parent\n"
            "SECRET_KEY = os.getenv('DJANGO_SECRET_KEY', 'stub-only')\n"
            "DEBUG = os.getenv('DJANGO_DEBUG', '1') == '1'\n"
            "ALLOWED_HOSTS: list[str] = []\n\n"
            "INSTALLED_APPS: list[str] = [\n"
            "    'django.contrib.contenttypes',\n"
            "    'django.contrib.staticfiles',\n"
            "]\n\n"
            "MIDDLEWARE: list[str] = []\n\n"
            "ROOT_URLCONF = 'tci.urls'\n"
            "TEMPLATES = [\n"
            "    {\n"
            "        'BACKEND': 'django.template.backends.django.DjangoTemplates',\n"
            "        'DIRS': [str(BASE_DIR / 'tci' / 'templates')],\n"
            "        'APP_DIRS': True,\n"
            "        'OPTIONS': {'context_processors': []},\n"
            "    }\n"
            "]\n"
            "WSGI_APPLICATION = 'tci.wsgi.application'\n"
            "ASGI_APPLICATION = 'tci.asgi.application'\n\n"
            "DATABASES = {\n"
            "    'default': {\n"
            "        'ENGINE': 'django.db.backends.sqlite3',\n"
            "        'NAME': str(BASE_DIR / 'db.sqlite3'),\n"
            "    }\n"
            "}\n\n"
            "STATIC_URL = 'static/'\n"
        ),
    }

    for rel, content in non_module_files.items():
        abs_path = ROOT / rel
        ensure_dir(abs_path.parent)
        status = write_if_missing_or_empty(abs_path, content)
        if status == "created":
            report["files_created"].append(rel)
        elif status == "populated_empty":
            report["files_populated_empty"].append(rel)
        else:
            report["files_skipped_nonempty"].append(rel)

    # Create package marker folders (components/tests/templates dirs will be created as needed)
    package_markers = [
        "tci/components/__init__.py",
        "tests/__init__.py",
        "tests/tci/__init__.py",
        "tests/tci/components/__init__.py",
    ]
    for rel in package_markers:
        abs_path = ROOT / rel
        ensure_dir(abs_path.parent)
        status = write_if_missing_or_empty(abs_path, "")
        if status == "created":
            report["files_created"].append(rel)
        elif status == "populated_empty":
            report["files_populated_empty"].append(rel)
        else:
            report["files_skipped_nonempty"].append(rel)

    # Process manifest-defined module/test/template files
    for rel_path, module_id in manifest_paths:
        abs_path = ROOT / rel_path

        # Ensure folder exists even if blocked
        ensure_dir(abs_path.parent)

        if module_id.startswith("("):
            # Non-module files handled above; package markers handled separately.
            continue

        # Block Chunk A modules (001-003) because their approved module definition source is missing.
        prefix = int(module_id.split("-")[1])
        if prefix in (1, 2, 3):
            report["blocked"].append(f"{rel_path} (missing approved Chunk A module definition source)")
            continue

        meta = modules.get(module_id)
        if not meta:
            report["blocked"].append(f"{rel_path} (module metadata not found in approved chunk sources)")
            continue

        # Choose content type by extension/path
        if rel_path.endswith(".py") and rel_path.startswith("tci/components/"):
            content = python_module_stub(meta, rel_path)
        elif rel_path.endswith(".py") and rel_path.startswith("tests/"):
            content = python_test_stub(meta, rel_path)
        elif rel_path.endswith(".html") and rel_path.startswith("tci/templates/"):
            content = template_stub(meta, rel_path)
        else:
            report["blocked"].append(f"{rel_path} (unrecognized stub file category)")
            continue

        status = write_if_missing_or_empty(abs_path, content)
        if status == "created":
            report["files_created"].append(rel_path)
        elif status == "populated_empty":
            report["files_populated_empty"].append(rel_path)
        else:
            report["files_skipped_nonempty"].append(rel_path)

    # Create missing __init__.py markers for component/test subpackages from the tree
    # (These are explicitly allowed as package markers.)
    for rel_path, module_id in manifest_paths:
        if not rel_path.startswith("tci/components/") and not rel_path.startswith("tests/tci/components/"):
            continue
        parts = Path(rel_path).parts
        # ensure __init__.py in each directory under these roots (up to component folder)
        # e.g., tci/components/c04_sessions_stop_state/__init__.py
        if "components" in parts:
            idx = parts.index("components")
            if idx + 1 < len(parts):
                comp_dir = Path(*parts[: idx + 2])
                init_rel = str(comp_dir / "__init__.py").replace("\\", "/")
                init_abs = ROOT / init_rel
                ensure_dir(init_abs.parent)
                status = write_if_missing_or_empty(init_abs, "")
                if status == "created":
                    report["files_created"].append(init_rel)
                elif status == "populated_empty":
                    report["files_populated_empty"].append(init_rel)
                else:
                    report["files_skipped_nonempty"].append(init_rel)

    # Print concise report
    def uniq(seq):
        seen = set()
        out = []
        for x in seq:
            if x not in seen:
                seen.add(x)
                out.append(x)
        return out

    report["files_created"] = uniq(report["files_created"])
    report["files_populated_empty"] = uniq(report["files_populated_empty"])
    report["files_skipped_nonempty"] = uniq(report["files_skipped_nonempty"])
    report["blocked"] = uniq(report["blocked"])

    print("FILES_CREATED", len(report["files_created"]))
    for p in report["files_created"]:
        print(" +", p)
    print("FILES_POPULATED_EMPTY", len(report["files_populated_empty"]))
    for p in report["files_populated_empty"]:
        print(" ~", p)
    print("FILES_SKIPPED_NONEMPTY", len(report["files_skipped_nonempty"]))
    for p in report["files_skipped_nonempty"]:
        print(" =", p)
    print("BLOCKED", len(report["blocked"]))
    for p in report["blocked"]:
        print(" !", p)

    return 0 if not report["blocked"] else 2


if __name__ == "__main__":
    raise SystemExit(main())

