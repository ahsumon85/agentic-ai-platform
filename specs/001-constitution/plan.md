# Plan 001: Applying the constitution

**Card:** [Day 01](https://github.com/ahsumon85/agentic-ai-platform/issues/15) (parent [#1](https://github.com/ahsumon85/agentic-ai-platform/issues/1))
**Status:** Draft
**Type:** Documentation only — no application code

## Purpose

This plan explains how the constitution in `spec.md` is applied in the repository: layout, branching, review, tooling, and the intended shape of the system later cards will build. It is a design sketch, not an implementation.

## How we apply the constitution

1. Start from the daily card. If the card opens a new topic, write or update `specs/0NN-<slug>/` first.
2. Implement only that card's scope, with tests that lock the relevant constitution rules (no invented price, no confirm without the seller, and so on).
3. Open one PR, wait for tests and review, merge, then take the next card.
4. When unsure whether a feature is allowed, the constitution wins. If a rule must change, change these docs in their own PR first.

## Repository layout

The repository is docs and a roadmap today. Later cards should grow into a layout like this (names may be adjusted in [Card 02](https://github.com/ahsumon85/agentic-ai-platform/issues/2), but the idea should stay small):

```text
specs/0NN-<slug>/{spec,plan,tasks}.md
src/agentic_ai_platform/          # FastAPI app, agent graph, tools, providers
  api/                            # HTTP routes: health, chat, seller actions
  agent/                          # LangGraph state, nodes, tool registry
  catalog/                        # catalog, FAQ, retrieval, stock/price
  orders/                         # drafts, confirmation, status
  channels/                       # chat API adapter, later Messenger
tests/                            # pytest; fakes, no live paid APIs
.eval/ or tests/evals/            # Card 12 fixtures and runner
.github/workflows/ci.yml
Dockerfile, docker-compose.yml, .devcontainer/
.env.example
pyproject.toml                    # ruff, pytest, mypy, project metadata
README.md, LICENSE
```

Do not create these application paths in this card.

## Branching and pull requests

- Default branch: `main`.
- Feature branch: `day-NN/0NN-<slug>` (this card uses `day-01/001-constitution`).
- Commit messages: conventional and short, for example `docs(specs): …` or `feat(catalog): …`.
- One card per PR. PR title: `Day NN: <short topic>`.
- PR body: what changed, how to review it, `Closes #<daily-issue>`, and `Part of #<parent-card>`.
- Do not merge your own PR until the card's tests and manual steps are done. This Day 01 PR is opened for review and is not merged here; [Day 04](https://github.com/ahsumon85/agentic-ai-platform/issues/18) links the README and merges.

## Tooling (lands in later cards)

Card 02 introduces the Python project. Expected tools, unless that card's spec chooses otherwise:

- **Python 3.12+** and a single package defined in `pyproject.toml`.
- **pytest** for unit and API tests, with fakes for LLMs, embeddings, and Messenger.
- **ruff** for lint and format, run locally and in CI.
- **mypy** (or equivalent) for type checking once the package exists.
- **FastAPI** and **LangGraph** as the application and agent runtime.
- Secrets only via environment variables; `.env` is gitignored; `.env.example` lists names without values that work in production.

## CI expectations

- CI (GitHub Actions, Card 02) runs ruff, mypy, and pytest on every pull request and on `main`.
- CI must be deterministic and free: no real API keys, no live OpenAI/Gemini/Facebook calls, no paid quota.
- A later eval job (Card 12) runs policy fixtures (no-invention, confirmation, handoff, language) in CI with a fake model.
- A failing constitution eval is a failing build.
- Optional live-model evals may exist as a manual or trusted workflow, never as a required check that needs a production secret.

## Intended system design

This is the target shape for later cards, not work for Day 01.

### Modules

| Module | Responsibility | First card |
| --- | --- | --- |
| Settings and app shell | Config, `GET /health`, Docker, CI | #2 |
| LLM providers | Common interface; OpenAI, Gemini, and a scripted fake | #3 |
| Agent loop | LangGraph state, retrieve/plan/tools/self-check/respond, step limit, `POST /chat` | #4 |
| Catalog and FAQ | Ingest, embeddings, retrieval with a score threshold | #5 |
| Search, stock, price | Tools that read the catalog; BDT; no bare model prices | #6 |
| Orders | Draft → seller confirm/reject → stock decrement; idempotent confirm | #7 |
| Memory and status | Durable conversations, customer memory, scoped order status | #8 |
| Language | Detect Bangla / English / mixed; reply policy; Banglish tests | #9 |
| Handoff | Escalation triggers, block tools, seller resume | #10 |
| Guardrails | Input/output filters, rate limits, cost cap, metrics | #11 |
| Evals | Fixture format, runner, CI gate | #12 |
| Messenger | Webhook verify, signature check, PSID mapping, Send API stub | #13 |
| Dashboard and deploy | Seller login, confirm/handoff screens, production deploy | #14 |

### Data flow

```text
Customer message (chat API, later Messenger)
    → language detection and input guardrails
    → load conversation + customer memory
    → agent graph (retrieve FAQ/catalog, plan, tools, self-check)
    → tools: search, stock/price, draft order, order status
    → if order draft: persist pending, notify seller, wait
    → if unsure or upset: hand off, stop state-changing tools
    → reply in the customer's language
    → structured log (ids, steps, tool names; no secrets)
Seller (API, later dashboard)
    → confirm/reject order, list handoffs, resume agent
```

Money never moves inside this loop. Confirmation is a seller action.

### Risks

| Risk | Why it matters | Mitigation |
| --- | --- | --- |
| Model invents stock, price, or policy | Loses customer trust; can create a sale the seller cannot fulfill | Tool-required figures; retrieval threshold; evals in CI |
| Order or payment without the seller | Real money and stock impact | Draft-only path; confirm endpoint; tests that block skip-confirm |
| Secrets leak in git or CI | Account takeover, Page abuse | `.gitignore`, `.env.example` only, CI without live keys |
| English-only quality | Most customers may write Bangla or Banglish | Language card, bilingual fixtures, Banglish tests |
| Scope creep | A 90-day plan fails if cards grow sideways | One card, one PR; simplicity rule; non-goals in this spec |
| Handoff too late or too often | Upset customers, or a seller flooded with escalations | Clear triggers in Card 10; tests for both sides |
| Cost overruns | Unbounded LLM usage | Daily cost cap and rate limits in Card 11 |

## Delivery for this card

- Add the three files under `specs/001-constitution/`.
- Commit on `day-01/001-constitution` and open a PR to `main`.
- Leave the README "Specs" note, final review, and merge to [Day 04](https://github.com/ahsumon85/agentic-ai-platform/issues/18).
- [Day 02](https://github.com/ahsumon85/agentic-ai-platform/issues/16) and [Day 03](https://github.com/ahsumon85/agentic-ai-platform/issues/17) review and tighten the constitution rules and the product spec if anything is unclear.
