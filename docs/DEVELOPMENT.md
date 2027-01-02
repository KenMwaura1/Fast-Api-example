# Development Guide

This guide covers setup, development workflow, and testing for the project.

## Prerequisites

- Python 3.12+
- PostgreSQL 14+
- Node.js 22+
- Docker & Docker Compose

## Local Setup

1. **Clone and Setup Python Environment**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install -r src/requirements.txt
   pip install -r src/dev-requirements.txt
   ```

2. **Database Migrations**
   The project uses Alembic for database migrations.
   ```bash
   cd src
   # Apply migrations to database
   alembic upgrade head
   
   # Create a new migration after model changes
   alembic revision --autogenerate -m "description"
   ```

3. **Environment Configuration**
   Copy `src/app/.env-example` to `src/.env` and adjust as needed.
   For production, set `ENVIRONMENT=production`, use a unique `SECRET_KEY` with at least 32 characters, and configure `ALLOWED_ORIGINS` with deployed frontend origins, without localhost.

4. **Run Development Server**
   ```bash
   ./run.sh
   ```

## Testing

Run tests using pytest:
```bash
export PYTHONPATH=$PYTHONPATH:$(pwd)/src
pytest src -v
```

`src/dev-requirements.txt` includes the `httpx2` package required by the current Starlette `TestClient`.

## Linting & Formatting

We use `ruff` for code quality:
```bash
# Check for issues
ruff check .

# Format code
ruff format .
```

The Ruff configuration ignores B008 because FastAPI dependency injection uses `Depends(...)` in function parameter defaults.

## Docker and CI

Docker Compose starts PostgreSQL, the API, and the Vue development server. The API health check depends on database connectivity, and services restart unless stopped:

```bash
docker compose up -d --build --wait
docker compose logs -f web
docker compose down
```

GitHub Actions runs backend tests and Ruff checks across Python 3.12–3.14, builds the frontend with Node.js 22 and 24, health-checks the Compose stack, and builds the Vue app before deploying GitHub Pages. Frontend dependencies are installed from `vue-client/yarn.lock`.

The latest Alembic migration adds `ix_notes_owner_deleted_created` to support owner-scoped note listing. Apply migrations with `cd src && alembic upgrade head`.
