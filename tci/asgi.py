"""
FILE: tci/asgi.py
MODULE: (entry point) — ASGI entry point
EPIC: (N/A) — (N/A)
RESPONSIBILITY: Provide ASGI application entry point.
EXPORTS: application
DEPENDS_ON: tci/settings.py
ACCEPTANCE_CRITERIA:
  - [ ] Stub-only file; no business logic.
HUMAN_REVIEW: No
"""

import os
from django.core.asgi import get_asgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'tci.settings')
application = get_asgi_application()
