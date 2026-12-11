# Agentic AI Platform

A spec-driven AI sales and support agent for Facebook Page (f-commerce) sellers.

Built for a Bangladesh-based small online seller who talks to customers on a Facebook Page. The agent answers product questions from a catalog and FAQ, checks stock and price, takes orders only after a human confirms, tracks order status, and hands off to a person when it should not decide on its own. It supports Bangla and English.

This repository starts as specs and a roadmap. Application code lands one card at a time.

## How we work

We build this product one card at a time. Each card is a GitHub issue with a mini spec. Do not start the next card until the current one is reviewed, tested, and merged.

For every card:

1. **Spec** — write `specs/0NN-<slug>/spec.md`, `plan.md`, and `tasks.md` first.
2. **Plan** — turn the spec into a short implementation plan and a task checklist.
3. **Tasks** — implement only what that card’s scope allows.
4. **PR** — open one pull request for that card.
5. **Test** — automated tests must pass (no real API keys in CI). Follow the card’s manual test steps.
6. **Merge** — merge only after review and tests pass. Then pick the next card.

## Specs and constitution

Every topic starts with a written spec. The first one is [`specs/001-constitution/`](specs/001-constitution/):

- [`spec.md`](specs/001-constitution/spec.md) — the constitution (rules C1–C25 that every card must follow) and the [product spec](specs/001-constitution/spec.md#product-spec) (users, core jobs, channels, success).
- [`plan.md`](specs/001-constitution/plan.md) — how the rules are applied: layout, branching, CI, and the intended system design.
- [`tasks.md`](specs/001-constitution/tasks.md) — the checklist that maps the work to the 90 daily cards.

## Roadmap

The board is [Agentic AI Platform – Roadmap](https://github.com/users/ahsumon85/projects/3). Work the cards in order. Every card starts in Todo.

### 90-day plan

The work is split into 90 daily cards, one focused 2–4 hour task per day, from 2026-12-06 (Day 1) to 2027-03-05 (Day 90). Each daily card is a sub-issue of its parent card above and lives on the [project board](https://github.com/users/ahsumon85/projects/3), with start and target dates set. Milestones: Month 1 – Foundation (due 2027-01-04), Month 2 – Selling features (due 2027-02-03), Month 3 – Safe, tested, live (due 2027-03-05).

| Month | Dates | Days | Parent card |
| --- | --- | --- | --- |
| 1 | Dec 6 – Dec 9 | 1–4 | #1 Constitution & product spec |
| 1 | Dec 10 – Dec 15 | 5–10 | #2 Project skeleton |
| 1 | Dec 16 – Dec 22 | 11–17 | #3 LLM provider layer |
| 1 | Dec 23 – Jan 4 | 18–30 | #4 Agent loop (days 26–30 are the buffer: tests, refactor, docs, retro, demo) |
| 2 | Jan 5 – Jan 11 | 31–37 | #5 Product catalog & FAQ (RAG) |
| 2 | Jan 12 – Jan 17 | 38–43 | #6 Product search, stock & price |
| 2 | Jan 18 – Jan 25 | 44–51 | #7 Order-taking with confirmation |
| 2 | Jan 26 – Jan 31 | 52–57 | #8 Order status & customer memory |
| 3 | Feb 1 – Feb 7 | 58–64 | #9 Bangla & English |
| 3 | Feb 8 – Feb 12 | 65–69 | #10 Human handoff |
| 3 | Feb 13 – Feb 17 | 70–74 | #11 Guardrails & cost caps |
| 3 | Feb 18 – Feb 22 | 75–79 | #12 Evals in CI |
| 3 | Feb 23 – Feb 28 | 80–85 | #13 Facebook Messenger |
| 3 | Mar 1 – Mar 5 | 86–90 | #14 Seller dashboard & deploy (day 90: deploy, demo video, portfolio write-up) |

Daily cards are labelled `daily` and titled `Day NN: ...`. Work them in order.

### Phase 1 — Foundations

- [#1 — Card 01: Constitution and product spec (docs only)](https://github.com/ahsumon85/agentic-ai-platform/issues/1)
- [#2 — Card 02: Project skeleton (FastAPI, config, CI, Docker, devcontainer)](https://github.com/ahsumon85/agentic-ai-platform/issues/2)
- [#3 — Card 03: LLM provider layer (OpenAI/Gemini, mocked in tests)](https://github.com/ahsumon85/agentic-ai-platform/issues/3)

### Phase 2 — Core agent

- [#4 — Card 04: Agent loop with LangGraph](https://github.com/ahsumon85/agentic-ai-platform/issues/4)
- [#5 — Card 05: Product catalog and FAQ knowledge base (RAG)](https://github.com/ahsumon85/agentic-ai-platform/issues/5)
- [#6 — Card 06: Product search and stock/price tool](https://github.com/ahsumon85/agentic-ai-platform/issues/6)

### Phase 3 — Commerce flow

- [#7 — Card 07: Order-taking tool with human-in-the-loop confirmation](https://github.com/ahsumon85/agentic-ai-platform/issues/7)
- [#8 — Card 08: Order status and customer memory](https://github.com/ahsumon85/agentic-ai-platform/issues/8)
- [#9 — Card 09: Bangla and English language handling](https://github.com/ahsumon85/agentic-ai-platform/issues/9)

### Phase 4 — Safety

- [#10 — Card 10: Human handoff and escalation](https://github.com/ahsumon85/agentic-ai-platform/issues/10)
- [#11 — Card 11: Guardrails, rate limits, and cost caps](https://github.com/ahsumon85/agentic-ai-platform/issues/11)
- [#12 — Card 12: Evals in CI](https://github.com/ahsumon85/agentic-ai-platform/issues/12)

### Phase 5 — Channel, admin, and deploy

- [#13 — Card 13: Facebook Messenger webhook integration](https://github.com/ahsumon85/agentic-ai-platform/issues/13)
- [#14 — Card 14: Seller admin dashboard and deploy](https://github.com/ahsumon85/agentic-ai-platform/issues/14)

## Run locally

You need Python 3.12 or newer. No API keys or other secrets are required: the skeleton starts, tests, and builds with the placeholder values in [`.env.example`](.env.example).

### Option 1: virtualenv

```bash
git clone https://github.com/ahsumon85/agentic-ai-platform.git
cd agentic-ai-platform

python3.12 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -e ".[dev]"

cp .env.example .env               # optional; .env is gitignored
set -a; source .env; set +a        # export APP_ENV and the other settings

uvicorn agentic_ai_platform.main:app --reload
```

Then open <http://localhost:8000/health>. It returns:

```json
{"status": "ok", "version": "0.1.0"}
```

The interactive API docs are at <http://localhost:8000/docs>.

`APP_ENV` is required (one of `local`, `test`, `production`). If it is missing, the app fails at startup with an error that names the setting. If you skip the `.env` step, run `APP_ENV=local uvicorn agentic_ai_platform.main:app --reload` instead.

Run the same checks that CI runs:

```bash
ruff check .
ruff format --check .
pytest
```

### Option 2: Docker

With Docker and Docker Compose installed:

```bash
docker compose up --build
```

`docker-compose.yml` loads the values from `.env.example`, so this works on a fresh clone without a `.env` file. Open <http://localhost:8000/health> again, then stop with `Ctrl+C` and `docker compose down`.

To use the image without Compose:

```bash
docker build -t agentic-ai-platform .
docker run --rm -p 8000:8000 --env-file .env.example agentic-ai-platform
```

### Devcontainer (VS Code / GitHub Codespaces)

[`.devcontainer/devcontainer.json`](.devcontainer/devcontainer.json) opens the project in a Python 3.12 container with the same toolchain. In VS Code, run **Dev Containers: Reopen in Container**, or create a Codespace from the repository on GitHub. The setup installs the project with its dev dependencies (`pip install -e ".[dev]"`), adds the Python and Ruff extensions, and forwards port 8000. After it opens, run the checks above (`ruff check .`, `ruff format --check .`, `pytest`) and start the server as in Option 1.

## License

[MIT](LICENSE) © 2026 Ahasan Habib
