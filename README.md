# Centralized Translation & Media Portal 🔧🌐

A compact, opinionated Python project (FastAPI) for multi-site translation synchronization and media control. Designed for demonstrations and small deployments with a simulated PostgreSQL backend (in-memory or SQLite for local use).

---

## 🚀 Purpose

- Centralize translations across multiple sites/locales.
- Track translation states and sync updates to connected sites.
- Manage media with deduplication (hash-based) and attach media assets to translations.
- Provide lightweight analytics for translation velocity and media usage.

---

## 🔍 Quick Features

- **Translation states**: Draft → In Review → Translated → Published.
- **Multi-site sync**: Push state and content updates to registered sites, with conflict detection.
- **Media deduplication**: Store media by content hash and avoid duplicates across projects/sites.
- **Usage analytics**: Summaries for translations per locale, average time-to-translate, and media duplicate counts.
- **Translation editor API**: Inline editing endpoints, suggestions, and locking for concurrent editors.
- **Simulated PostgreSQL**: Easily swap in a real Postgres DB; default dev mode uses a simulated store.

---

## 📁 Project Layout (example)

- `app/main.py` — FastAPI entrypoint
- `app/models.py` — Pydantic and DB models (simulated)
- `app/api/translations.py` — Translation endpoints
- `app/api/media.py` — Media endpoints and dedup logic
- `app/services/sync.py` — Multi-site sync & conflict resolution
- `app/services/analytics.py` — Analytics summarizers
- `tests/` — Unit tests

---

## 📘 User Scenarios (short)

1. **Translator** ✍️
   - Opens the translation editor for a given locale, edits content, moves status to *In Review*.
   - Adds or attaches media assets; the system prevents duplicate uploads by checking media hash.

2. **Reviewer** ✅
   - Reviews *In Review* items and approves (moves to *Translated*), or requests changes (back to *Draft*).

3. **Site Integrator** 🔗
   - Registers a site to receive sync updates. When content is *Published*, the portal queues a push to registered sites and reports success/failure.

4. **Content Admin** 📊
   - Checks analytics dashboard for translation backlog, per-locale throughput, and media duplication hotspots.

---

## 🔁 Translation Workflow

1. Create translation item in `Draft`.
2. Translator edits via `POST /translations/{id}/edit` and moves to `In Review`.
3. Reviewer `POST /translations/{id}/review` → `Translated` or back to `Draft`.
4. On `Published`, `services/sync` enqueues pushes to registered sites; conflict detection uses last-edit timestamps and optional manual merge.

> Note: Workflow is implemented with simple optimistic locking and timestamp-based conflict detection in dev mode.

---

## 🧩 Example API Usage

- Create translation

  `POST /translations` {"key": "home.title", "locale": "es", "content": "..."}

- Update state

  `POST /translations/{id}/state` {"state": "In Review"}

- Upload media (dedupe)

  `POST /media` (multipart file) → returns `{ "media_id": "..", "duplicate": false }`

- Analytics summary

  `GET /analytics/summary?since=2026-01-01`

---

## ⚙️ Implementation Notes

- FastAPI is used for quick APIs and auto-generated docs (`/docs`).
- Simulated PostgreSQL means an easy in-memory store or SQLite during development; switching to real Postgres only needs configuration changes (connection URL and migrations).
- Media deduplication is content-hash (e.g., SHA256) + reference counting; collisions are handled by checking file metadata and re-hashing on mismatch.

---

## 💡 Special Features & Extensions

- **Translation editor helpers**: suggestion scoring (fuzzy match) and phrase memory.
- **Analytics**: per-locale throughput, mean time-to-translate, backlog heatmap, and media duplicate counts.
- **Sync robustness**: retry queues with exponential backoff and conflict alerts.
- **Role-based access**: Translator, Reviewer, Admin with scoped endpoints.

---

## 🧪 Running Locally

1. Install dependencies: `pip install -r requirements.txt` (FastAPI, Uvicorn, etc.)
2. Run dev server: `uvicorn app.main:app --reload`
3. Open API docs: `http://localhost:8000/docs`


**Docker / Postgres (dev)**

- Start Postgres and the app:

  `docker compose up --build`

- Environment variables are picked from `docker-compose.yml` and you can use `.env` or `.env.example` to override.

> For tests: `pytest tests/` (analytics and dedup logic have focused unit tests).

---

## 📄 License & Contributions

- MIT-style license. Contributions welcome—please open issues or PRs with focused changes.

---

## ✨ Tips

- Start with the simulated DB and write integration tests against `app/services/sync` and `app/services/analytics` before switching to Postgres.
- Use fixtures to simulate uploads and translation timelines to validate analytics.

---

Thanks for trying this project! If you'd like, I can also scaffold a minimal FastAPI app and example tests to go with this README. ✅


