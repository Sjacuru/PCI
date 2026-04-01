"""
FILE: manage.py
MODULE: (entry point) — Django management entry point
EPIC: (N/A) — (N/A)
RESPONSIBILITY: Provide the Django command-line entry point.
EXPORTS: N/A
DEPENDS_ON: (config)
ACCEPTANCE_CRITERIA:
  - [ ] Stub-only file; no business logic.
HUMAN_REVIEW: No
"""

import os
import sys


def main() -> None:
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'tci.settings')
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError('Django is required to run this project') from exc
    execute_from_command_line(sys.argv)


if __name__ == '__main__':
    main()
