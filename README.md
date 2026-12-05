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

The full board lives on the [Agentic AI Platform – Roadmap](https://github.com/users/ahsumon85/projects) project (link will be updated once the project is created). Cards will be listed here after the issues are opened.

## License

[MIT](LICENSE) © 2026 Ahasan Habib
