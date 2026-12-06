# Spec 002: Project skeleton

**Card:** [Day 05](https://github.com/ahsumon85/agentic-ai-platform/issues/19) (parent [#2](https://github.com/ahsumon85/agentic-ai-platform/issues/2))
**Status:** Draft
**Type:** Documentation only on Day 05 — no application code until Day 06

This spec follows the [constitution](../001-constitution/spec.md) (rules C1–C25). It names the rules it leans on by ID and must not weaken them.

## Goal

Create the empty, runnable project skeleton that every later card builds on: a Python package with typed settings, a FastAPI app with `GET /health`, Ruff and pytest in GitHub Actions without secrets, a Docker image, and a devcontainer. There is no agent logic, no LLM call, and no Facebook code in this card.

## Requirements

### Package and settings

- R1. One Python package, `agentic_ai_platform`, defined in `pyproject.toml` (Python 3.12+). Layout is `src/agentic_ai_platform/` (see [plan.md](plan.md)).
- R2. `.env.example` lists every setting name with a placeholder value only, never a real value (C19). `.env` is gitignored.
- R3. Settings are read from environment variables by a typed settings class (Pydantic settings or equivalent).
- R4. A missing required setting fails clearly at startup with a message that names the setting. Tests construct settings explicitly and are not affected.
- R5. The skeleton has no required secret. No LLM, Facebook, or payment key is needed to start, test, or build (C5, C19).

### API

- R6. An app factory creates the FastAPI app; one entrypoint serves it.
- R7. `GET /health` returns HTTP 200 and a JSON body with `status` (`"ok"`) and `version` (the package version).
- R8. `/health` reads no database or external service and makes no network call, so a host or Docker can probe it cheaply.

### Quality and CI

- R9. Ruff settings live in `pyproject.toml`. `ruff check` and `ruff format --check` pass.
- R10. pytest has at least one test for `GET /health` (status code and body) using the FastAPI test client, and one test that settings load from the environment.
- R11. A GitHub Actions workflow runs Ruff (lint and format check) and pytest on every pull request and on `main`. It uses no secrets and sets no API keys (C3, C5).
- R12. The type-check step (mypy or equivalent, named in the constitution's CI expectations) is not required in this card. It joins CI when a later card's spec adds it (C7).

### Docker and devcontainer

- R13. A `Dockerfile` runs the API. `docker-compose.yml` starts it using `.env.example` values.
- R14. `.devcontainer/devcontainer.json` opens the project in Codespaces or VS Code with the same Python toolchain and can run the tests.

### Documentation

- R15. The root README gains a short "Run locally" section covering a virtualenv and Docker. The rest of the README is not rewritten.

## Out of scope

- LLM calls, LangGraph, RAG, agent tools, or authentication.
- A chat UI, a `POST /chat` route, or any seller or customer endpoint.
- Facebook or Messenger code, payments, or shipping.
- A database or persistent storage.
- Real API keys in CI or in any committed file (C19).
- A type-check CI step, structured logging, rate limits, or metrics. Later cards own these (C24, C25).
- Production deployment (Day 90).

## Constitution rules this card must respect

| Rule | What it means here |
| --- | --- |
| C1 | Day 05 adds only `spec.md`, `plan.md`, and `tasks.md` for this topic. Code lands from Day 06. |
| C2 | One daily card, one PR titled `Day NN: …` with `Closes #<card>` and `Part of #2`. |
| C3 | A PR merges only when every CI check passes on its last commit (CI is added on Day 08). |
| C4 | The `/health` and settings behaviors ship with tests that fail without the change. |
| C5 | CI and default tests make no call to a real LLM, embedding, payment, or Facebook API. |
| C6 | A card is done when its "Done when" boxes are ticked, tests are green, and its PR is merged. |
| C7 | Each dependency or file added traces to a line in this spec. No agent or Facebook dependency is added. |
| C19 | `.env.example` holds placeholders only; `.env` is gitignored. |

## Acceptance criteria

- [ ] `GET /health` returns HTTP 200 with a JSON body containing `status` and `version`.
- [ ] `ruff check` and `ruff format --check` pass in CI.
- [ ] pytest has at least one test for `/health`, and CI runs it.
- [ ] The app starts with Docker using `.env.example` values and no real secrets.
- [ ] `.devcontainer` is present and documented.
- [ ] The README explains how to run the app locally.
- [ ] CI and `.env.example` need no `OPENAI_API_KEY`, `GEMINI_API_KEY`, or Facebook token.
- [ ] No agent, tool, LLM, or Facebook code is added.

## Tests

- pytest: `GET /health` returns 200 and the expected body.
- pytest: settings load from environment variables; a missing required value raises a clear error.
- CI runs with no API keys set and still passes (C5).

### Manual review

1. Create a virtualenv, install the project, start the dev server, and open `/health`.
2. Run `ruff check`, `ruff format --check`, and `pytest` locally and confirm the results match CI.
3. Run `docker compose up` and request `/health` again.
4. Confirm `.env.example` has only placeholders and `.env` is gitignored.
