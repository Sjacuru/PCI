"""
FILE: tci/settings.py
MODULE: (config) — Django settings
EPIC: (N/A) — (N/A)
RESPONSIBILITY: Provide minimal Django settings for local modular monolith + SQLite.
EXPORTS: settings
DEPENDS_ON: .env (runtime)
ACCEPTANCE_CRITERIA:
  - [ ] Stub-only file; no business logic.
HUMAN_REVIEW: No — Minimal Django scaffold; production must set `DJANGO_SECRET_KEY`, `DJANGO_DEBUG`,
  and `ALLOWED_HOSTS` appropriately. Gate cleared 2026-04-01 (see `Plan/PIPELINE.md` module review log).
"""

from pathlib import Path
import os

BASE_DIR = Path(__file__).resolve().parent.parent
SECRET_KEY = os.getenv('DJANGO_SECRET_KEY', 'stub-only')
DEBUG = os.getenv('DJANGO_DEBUG', '1') == '1'
ALLOWED_HOSTS: list[str] = []

INSTALLED_APPS: list[str] = [
    'django.contrib.contenttypes',
    'django.contrib.staticfiles',
]

MIDDLEWARE: list[str] = []

ROOT_URLCONF = 'tci.urls'
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [str(BASE_DIR / 'tci' / 'templates')],
        'APP_DIRS': True,
        'OPTIONS': {'context_processors': []},
    }
]
WSGI_APPLICATION = 'tci.wsgi.application'
ASGI_APPLICATION = 'tci.asgi.application'

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': str(BASE_DIR / 'db.sqlite3'),
    }
}

STATIC_URL = 'static/'
