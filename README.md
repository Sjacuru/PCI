# PCI / TCI — Time Control Interface

Single-household family system for **children’s gaming and screen time**: weekly schedules, live balance and consumption, **sessions** (normal vs exceptional), **observations** (admin and child), **time requests** and **cases**, **household rules**, **voice/direct commands**, and a **Judge** contract (recommendations and proposed actions—**never autonomous execution** without mother approval where required by the PRD).

This repository combines **document-driven planning** (`Plan/`) with a **Django modular monolith** skeleton and **in-memory domain contracts** under `tci/` (persistence and full UI are still to be wired).

---

## How the system works (conceptual)

1. **Identity & household** — One household boundary; users have roles (mother, father, child). Child profiles hold display metadata used across features.
2. **Scheduling & time** — Per-child **Monday–Sunday** schedules (minutes internally, **HH:MM** in views). **Balance** combines allowed time, consumption, carryover within the week, manual adjustments, and debt reset semantics (Monday per PRD).
3. **Sessions** — Session requests are classified (normal auto-approved vs exceptional). Exceptional paths and high-impact actions tie into **mother approval** (governance module). **Administrative stop** can halt play.
4. **Observations** — Admins log observations about a child; children can log **self** or **peer** observations. Text is stored **verbatim**; child-facing **display** filtering for inadequate language is a documented boundary (see `FR019_*` in code and `Plan/CONTEXT.md`).
5. **Requests, cases, Judge** — Time requests and cases can trigger **Judge evaluation** envelopes (recommendation, optional proposed action, reasoning summary). Summaries are **stored and linked** to the originating request/case. **No autonomous execution**: Judge-linked execution goes through the **no-autonomous-execution guard** and **MODULE-010-02** approval rules.
6. **Rules & low-risk automation** — Household rules (severity, reward/penalty) live in a registry; some **low-risk** paths can proceed with audit when they match configured rules.
7. **Commands** — Voice/direct intake normalizes to the same routing; below-confidence or unknown intent yields **clarification**, not silent execution.
8. **History & privacy** — History types are explicit (observations, decisions, commands, time changes, etc.). **Child views** hide raw **admin** observations by default and only expose allowed kinds; admin merges broader history per contracts.

Requirements are traceable to **`Plan/01_PRD/PRD.md`** by **FR-### / NFR-###** IDs referenced in module docstrings and tests.

---

## Repository layout

| Path | Purpose |
|------|--------|
| `Plan/` | PRD, EPIC, MDAP, architecture, folder structure, `PIPELINE.md`, `CONTEXT.md`, gates |
| `tci/` | Django project (`settings.py`, `urls.py`) and **`tci/components/c##_…/`** domain modules (`module_XXX_YY.py` ↔ MDAP **MODULE-XXX-YY**) |
| `tests/tci/` | Unit tests mirroring component layout |
| `tools/` | e.g. stub generators (optional) |

Naming is intentionally **stable and grep-friendly** (component buckets `c06_judge_system`, module files `module_006_02.py`). See `Plan/development.md` § *codified folders*.

---

## Requirements

- **Python 3.10+** (recommended)
- **Django** — see `requirements.txt`

```bash
pip install -r requirements.txt
```

---

## Tests

Domain logic is validated with the standard library:

```bash
python -m unittest discover -s tests/tci -p "test_*.py" -v
```

---

## Django (minimal shell)

```bash
python manage.py check
```

Set environment variables for anything beyond local stub use, for example:

- `DJANGO_SECRET_KEY` — required for real deployments (see `tci/settings.py`)
- `DJANGO_DEBUG` — `1` or `0`

`urlpatterns` in `tci/urls.py` are intentionally empty until UI routes are added.

---

## Governance & human review

Module headers used to carry **`HUMAN_REVIEW: Yes`** flags for high-risk areas. Cleared items are listed in **`Plan/PIPELINE.md`** (*Module `HUMAN_REVIEW` resolutions*). That log is a **repository audit trail**, not a substitute for production security and compliance review.

---

## Further reading

- **`Plan/README_PLAN.md`** — how planning artifacts fit together  
- **`Plan/PIPELINE.md`** — phase order and implementation trace  
- **`Plan/CONTEXT.md`** — immutable project constraints and stakeholder resolutions (do not edit casually)
