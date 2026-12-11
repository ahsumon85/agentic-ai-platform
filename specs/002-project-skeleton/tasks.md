# Tasks 002: Project skeleton

**Card:** [Day 05](https://github.com/ahsumon85/agentic-ai-platform/issues/19) (parent [#2](https://github.com/ahsumon85/agentic-ai-platform/issues/2))
**Status:** Draft

This checklist maps [spec.md](spec.md) and [plan.md](plan.md) to the daily cards for parent #2. Each card follows the [constitution](../001-constitution/spec.md): one card, one PR, tests green before merge.

## Acceptance for a task

A task is done when its outputs exist on the card's branch, they match the spec and the constitution, and the tests named on the card are green (CI is green from Day 08).

## Parent #2 — Project skeleton

### Day 05 — Write the spec files ([#19](https://github.com/ahsumon85/agentic-ai-platform/issues/19))

- [x] Read parent [#2](https://github.com/ahsumon85/agentic-ai-platform/issues/2) (scope, out of scope, acceptance criteria).
- [x] Write `specs/002-project-skeleton/spec.md`.
- [x] Write `specs/002-project-skeleton/plan.md`.
- [x] Write `specs/002-project-skeleton/tasks.md` (this checklist).
- [x] Commit on `day-05/002-project-skeleton`.

**Done when:** all three files exist and are committed; no application code is in the diff.

### Day 06 — Package, settings, `.env.example` ([#20](https://github.com/ahsumon85/agentic-ai-platform/issues/20))

- [x] Create `src/agentic_ai_platform/` and `pyproject.toml` with dependencies (R1).
- [x] Add `.env.example` with placeholders only and gitignore `.env` (R2).
- [x] Add the typed `Settings` class that reads environment variables, with a clear missing-value error (R3, R4).
- [x] Add a test that settings load from the environment (R10).

**Done when:** `pip install -e .` works in a fresh virtualenv; the settings test passes; `.env` is gitignored. Enforces C19.

### Day 07 — App and `GET /health` ([#21](https://github.com/ahsumon85/agentic-ai-platform/issues/21))

- [x] Add the app factory and entrypoint (R6).
- [x] Add `GET /health` returning `status` and `version` as JSON (R7, R8).
- [x] Add a pytest using the FastAPI test client (R10).
- [x] Run the dev server and open `/health`.

**Done when:** `GET /health` returns 200 with a JSON body and the health test passes. Enforces C4.

### Day 08 — Ruff and CI ([#22](https://github.com/ahsumon85/agentic-ai-platform/issues/22))

- [x] Add Ruff settings to `pyproject.toml` (R9).
- [x] Add `.github/workflows/ci.yml` running `ruff check`, `ruff format --check`, and `pytest` (R11).
- [x] Push, watch the first CI run, and fix what it finds.

**Done when:** CI is green on the branch and the workflow uses no secrets. Enforces C3, C5, C19.

### Day 09 — Docker and devcontainer ([#23](https://github.com/ahsumon85/agentic-ai-platform/issues/23))

- [ ] Write the `Dockerfile` (R13).
- [ ] Add `docker-compose.yml` that loads `.env.example` values (R13).
- [ ] Add `.devcontainer/devcontainer.json` with the Python toolchain (R14).
- [ ] Build the image and request `/health` from the container.

**Done when:** `docker compose up` serves `/health`; the devcontainer opens and can run the tests.

### Day 10 — README, full test run, merge ([#24](https://github.com/ahsumon85/agentic-ai-platform/issues/24))

- [ ] Run `ruff check`, `ruff format --check`, and `pytest` with no API keys.
- [ ] Walk through the manual steps in parent #2.
- [ ] Add the "Run locally" section to the README (venv and Docker) (R15).
- [ ] Tick every acceptance criterion on parent #2 that now passes.
- [ ] Open the PR, read the diff, wait for CI, then merge with a normal merge and delete the branch.

**Done when:** all acceptance criteria on parent #2 are ticked and the PR is merged to `main` with CI green. Enforces C2, C6.

## Traceability

| Spec requirement | Card |
| --- | --- |
| R1–R5 package, `.env.example`, settings | Day 06 |
| R6–R8 app and `/health` | Day 07 |
| R9, R11, R12 Ruff and CI | Day 08 |
| R13–R14 Docker and devcontainer | Day 09 |
| R15 README run-locally | Day 10 |
| R10 tests | Day 06, Day 07 |
