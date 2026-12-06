# Plan 002: Project skeleton

**Card:** [Day 05](https://github.com/ahsumon85/agentic-ai-platform/issues/19) (parent [#2](https://github.com/ahsumon85/agentic-ai-platform/issues/2))
**Status:** Draft
**Type:** Documentation only on Day 05 — a design sketch, not an implementation

## Purpose

This plan turns [spec.md](spec.md) into a small design for Days 06–10. It follows the [constitution](../001-constitution/spec.md) and the layout sketch in [plan 001](../001-constitution/plan.md). If a name here must change, change it in the card that creates it and update these files in the same PR.

## Design

### Layout (created by Days 06–10)

```text
pyproject.toml                       # metadata, dependencies, Ruff and pytest config
.env.example                         # placeholder values only
.gitignore                           # includes .env
src/agentic_ai_platform/
  __init__.py                        # __version__
  config.py                          # Settings (typed, from environment)
  main.py                            # create_app() and module-level app
tests/
  test_settings.py
  test_health.py
.github/workflows/ci.yml
Dockerfile
docker-compose.yml
.devcontainer/devcontainer.json
README.md                            # gains a "Run locally" section
```

No `api/`, `agent/`, `catalog/`, `orders/`, or `channels/` packages exist yet. They arrive with the cards that need them (C7).

### Modules

| Module | Responsibility | Card |
| --- | --- | --- |
| `pyproject.toml` | Package metadata, runtime dependencies (FastAPI, Uvicorn, Pydantic settings), dev dependencies (pytest, httpx, Ruff), tool config | Day 06, Day 08 |
| `config.py` | `Settings` class reading environment variables; clear error when a required value is missing | Day 06 |
| `main.py` | `create_app()` builds the FastAPI app and registers `GET /health`; `app` is the ASGI entrypoint | Day 07 |
| `tests/` | Settings and health tests using the FastAPI test client | Day 06, Day 07 |
| `ci.yml` | Ruff check, Ruff format check, pytest on pull requests and `main`; no secrets | Day 08 |
| `Dockerfile`, `docker-compose.yml` | Build and run the API from `.env.example` values | Day 09 |
| `.devcontainer/` | Same Python toolchain in Codespaces or VS Code | Day 09 |
| `README.md` | "Run locally" for venv and Docker | Day 10 |

### Data flow

```text
Environment variables (.env, compose, or CI env)
    → Settings (validated at startup; missing required value → clear error)
    → create_app(settings)
    → GET /health → {"status": "ok", "version": "<package version>"}
```

`/health` touches only the version string. It never reads a database, an LLM, or Facebook.

### Settings

Names stay generic and carry placeholder values in `.env.example`. A real value never enters git (C19). Application settings for this card are limited to what the skeleton needs, such as environment name, log level, host, and port. Provider and Facebook keys are added by the cards that use them (Cards 03 and 13), not here.

### CI

- Triggers: `pull_request` and `push` to `main`.
- Steps: set up Python, install the project with dev dependencies, `ruff check`, `ruff format --check`, `pytest`.
- No `secrets.*` references and no API key environment variables (C5, C19).
- Type checking is added by a later card's spec, not here (R12).

### Docker and devcontainer

- The image installs the package and runs Uvicorn on the configured port.
- `docker-compose.yml` loads `.env.example` values, so `docker compose up` works on a fresh clone with no secrets.
- The devcontainer uses a Python 3.12 image, installs the project with dev dependencies, and can run `pytest`.

## Risks

| Risk | Why it matters | Mitigation |
| --- | --- | --- |
| A real secret lands in git through `.env` or compose | Account takeover; breaks C19 | `.env` gitignored, `.env.example` placeholders only, review before each push |
| CI needs a key and goes red or leaks one | Breaks C3 and C5 | Workflow has no secrets; run tests with no keys set |
| Skeleton grows agent or Facebook code | Scope creep; breaks C7 | Out-of-scope list in the spec; one card, one PR |
| Docker and local runs drift | "Works on my machine" | One `pyproject.toml`; compose uses the same entrypoint as local |
| Settings fail at import time in tests | Fragile tests | Tests build `Settings` explicitly; startup validation lives in the app entrypoint |

## Delivery for this card

- Add the three files under `specs/002-project-skeleton/` and nothing else (C1).
- Commit on `day-05/002-project-skeleton` and open a PR to `main` titled `Day 05: …` with `Closes #19` and `Part of #2`.
- Days 06–09 add code; Day 10 adds the README section, ticks parent #2, and merges.
