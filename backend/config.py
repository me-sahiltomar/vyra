"""
config.py
----------
Centralised application configuration loaded from .env.

All services import settings from here — no os.getenv() scattered
across the codebase.
"""

import os
from pathlib import Path

# Load .env if python-dotenv is available (graceful fallback otherwise)
try:
    from dotenv import load_dotenv
    load_dotenv(dotenv_path=Path(__file__).parent / ".env")
except ImportError:
    pass  # python-dotenv not installed → rely on real environment variables

# ── Database ──────────────────────────────────────────────────────────────────
# DB_PATH can be absolute or relative to this file's directory.
_raw_db_path = os.getenv("DB_PATH", "vyra.db")
DB_PATH: str = (
    _raw_db_path
    if os.path.isabs(_raw_db_path)
    else str(Path(__file__).parent / _raw_db_path)
)

# ── Server ────────────────────────────────────────────────────────────────────
HOST:   str = os.getenv("HOST",   "0.0.0.0")
PORT:   int = int(os.getenv("PORT",   "8000"))
RELOAD: bool = os.getenv("RELOAD", "true").lower() == "true"

# ── Application ───────────────────────────────────────────────────────────────
APP_ENV:   str = os.getenv("APP_ENV",   "development").lower()
LOG_LEVEL: str = os.getenv("LOG_LEVEL", "DEBUG").upper()

# ── CORS ──────────────────────────────────────────────────────────────────────
_default_origins = (
    "http://localhost:3000,"
    "http://127.0.0.1:3000,"
    "http://localhost:3456,"
    "http://127.0.0.1:3456,"
    "http://localhost:5173,"
    "http://127.0.0.1:5500,"
    "http://localhost:8080"
)
CORS_ORIGINS: list[str] = [
    origin.strip()
    for origin in os.getenv("CORS_ORIGINS", _default_origins).split(",")
    if origin.strip()
]

# ── Security ───────────────────────────────────────────────────────────────────
_INSECURE_DEFAULT_SECRET = "dev-only-insecure-secret-change-in-production"
SECRET_KEY: str = os.getenv("SECRET_KEY", _INSECURE_DEFAULT_SECRET)

if APP_ENV == "production" and (
    not SECRET_KEY or SECRET_KEY in {_INSECURE_DEFAULT_SECRET, "your-secret-key-change-in-production"}
):
    raise RuntimeError(
        "SECRET_KEY must be set to a strong random value when APP_ENV=production."
    )
