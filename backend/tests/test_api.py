"""
Smoke tests for the H²OS FastAPI backend.

Uses an isolated temporary SQLite database so tests never modify local data.
"""

import os
import sys
import tempfile
from pathlib import Path

# Point DB_PATH at a temp file BEFORE importing backend modules
_TMP_DIR = tempfile.TemporaryDirectory()
os.environ["DB_PATH"] = str(Path(_TMP_DIR.name) / "test_vyra.db")
os.environ["APP_ENV"] = "development"
os.environ["SECRET_KEY"] = "test-secret-key-for-pytest-only"

BACKEND_DIR = Path(__file__).resolve().parent.parent
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

from fastapi.testclient import TestClient  # noqa: E402
from main import app  # noqa: E402

client = TestClient(app)


def test_root_endpoint():
    res = client.get("/")
    assert res.status_code == 200
    body = res.json()
    assert body["status"] == "running"
    assert body["api_version"] == "v1"


def test_health_ping():
    res = client.get("/api/v1/health/ping")
    assert res.status_code == 200


def test_habits_and_nutrition_read():
    habits = client.get("/api/v1/habits/")
    assert habits.status_code == 200

    daily = client.get("/api/v1/nutrition/daily")
    assert daily.status_code == 200


def test_health_score_and_insights():
    score = client.get("/api/v1/health/score")
    assert score.status_code == 200

    insights = client.get("/api/v1/insights/")
    assert insights.status_code == 200


def test_validation_error_returns_structured_400():
    # Missing required fields should trigger the custom structured 400 handler
    res = client.post("/api/v1/auth/login", json={})
    assert res.status_code == 400
    body = res.json()
    assert body["status_code"] == 400
    assert "error" in body
