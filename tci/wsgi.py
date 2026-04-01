"""
FILE: tci/wsgi.py
MODULE: (entry point) — WSGI entry point
EPIC: (N/A) — (N/A)
RESPONSIBILITY: Provide WSGI application entry point.
EXPORTS: application
DEPENDS_ON: tci/settings.py
ACCEPTANCE_CRITERIA:
  - [ ] Stub-only file; no business logic.
HUMAN_REVIEW: No
"""

import os
from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'tci.settings')
application = get_wsgi_application()
