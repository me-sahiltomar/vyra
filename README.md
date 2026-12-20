# VYRA Health OS (H²OS)

**Human Health Operating System — Final Year Capstone Prototype**

> *A unified platform for tracking nutrition, fitness, habits, and health insights with rule-based workout generation and dynamic health scoring.*

---

## Key Features

- **Nutrition Tracking:** Meal logging with macro breakdown (calories, protein, carbs, fats, fiber) and health scoring.
- **Habit Management:** Daily habit tracking with streaks, water intake, sleep logging, and completion analytics.
- **Fitness Intelligence:** Rule-based workout suggestions adapted to environmental conditions.
- **Health Insights:** Real-time scoring, trends, and structured CSV/report exports.
- **Authentication & Protection:** JWT authentication (`python-jose` + `passlib`), `slowapi` rate limiting, structured validation/error responses, and configurable CORS.
- **Local Persistence:** SQLite database (`vyra.db`) auto-initialized on startup (excluded from Git).

---

## Architecture

```text
Browser (Vanilla JS ES6+ / CSS / Chart.js)
        │  REST / JSON + Bearer JWT
        ▼
FastAPI Backend (backend/main.py)
 ├── routes/       auth · core (nutrition, habits, health) · extended · export
 ├── services/     auth_service · core_services · extended_services · db
 ├── schemas/      Pydantic v2 request/response models
 ├── middleware/   CSRF protection · CORS · SlowAPI rate limiting
 └── SQLite        Auto-created via DB_PATH (default: backend/vyra.db)
```

---

## Tech Stack

- **Frontend:** Vanilla JavaScript (ES6+), custom CSS design system, Chart.js.
- **Backend:** FastAPI (Python 3.11+), SQLite, Pydantic v2, `slowapi`, `python-jose` (JWT), `passlib[bcrypt]`.

---

## Running Locally

### 1. Backend Setup
```bash
cd backend
python -m venv .venv

# Windows:
.venv\Scripts\activate
# macOS / Linux:
source .venv/bin/activate

pip install -r requirements.txt
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
uvicorn main:app --reload --port 8000
```
Interactive API docs are available at `http://localhost:8000/docs` (Swagger UI) and `http://localhost:8000/redoc`.

### 2. Frontend Setup
Serve the repository root with any static server:
```bash
python -m http.server 3000
```
Then open `http://localhost:3000` (or `http://127.0.0.1:3000`).

---

## API Summary (`/api/v1`)

| Domain | Method & Path | Purpose |
|---|---|---|
| **Health** | `GET /api/v1/health/ping` | Service health check |
| **Health** | `GET /api/v1/health/score` | Dynamic composite health score |
| **Auth** | `POST /api/v1/auth/register` | Create user & issue JWT |
| **Auth** | `POST /api/v1/auth/login` | Authenticate & issue JWT |
| **Nutrition** | `POST /api/v1/nutrition/add-meal` | Log a meal entry |
| **Nutrition** | `GET /api/v1/nutrition/daily` | Daily macro summary |
| **Nutrition** | `DELETE /api/v1/nutrition/remove-meal` | Remove a logged meal |
| **Habits** | `GET /api/v1/habits/` | List habits & streaks |
| **Habits** | `POST /api/v1/habits/update` | Toggle/update habit completion |
| **Habits** | `POST /api/v1/habits/log-water` | Log water intake |
| **Habits** | `POST /api/v1/habits/log-sleep` | Log sleep duration |
| **Fitness** | `GET /api/v1/fitness/today` | Rule-based workout plan |
| **Environment** | `GET /api/v1/environment/` | Environmental context |
| **Insights** | `GET /api/v1/insights/` | Trend & insight synthesis |
| **Demo** | `POST /api/v1/demo/reset` | Reset demo state |

---

## Running Tests

```bash
cd backend
pip install pytest httpx
pytest -v
```

---

## Documentation

See [PROJECT_DOCUMENTATION.md](PROJECT_DOCUMENTATION.md) for detailed architectural specifications, endpoint schemas, and data flow models.
