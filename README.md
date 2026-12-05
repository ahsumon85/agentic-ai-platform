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

## Roadmap

The board is [Agentic AI Platform – Roadmap](https://github.com/users/ahsumon85/projects/3). Work the cards in order. Every card starts in Todo.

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

## License

[MIT](LICENSE) © 2026 Ahasan Habib
