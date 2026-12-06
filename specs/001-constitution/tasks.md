# Tasks 001: Constitution and product spec

**Card:** [Day 01](https://github.com/ahsumon85/agentic-ai-platform/issues/15) (parent [#1](https://github.com/ahsumon85/agentic-ai-platform/issues/1))
**Status:** Draft

This checklist is the work governed by this spec. Day 01 lands the three files. Days 02–04 finish parent #1. Days 05–90 are the remaining daily cards; each must follow the constitution.

## Acceptance for a task

A task is done when its outputs exist on the card's branch, they match the constitution, and (from Card 02 onward) the tests named on that card are green. No task in this file adds application code to the Day 01 pull request.

## Parent #1 — Constitution and product spec

### Day 01 — Write the spec files ([#15](https://github.com/ahsumon85/agentic-ai-platform/issues/15))

- [x] Read parent [#1](https://github.com/ahsumon85/agentic-ai-platform/issues/1) and the root README.
- [x] Write `specs/001-constitution/spec.md` (goal, constitution, product spec, out of scope, acceptance).
- [x] Write `specs/001-constitution/plan.md` (layout, branching, CI, tooling, modules, data flow, risks).
- [x] Write `specs/001-constitution/tasks.md` (this checklist, mapped to the daily cards).
- [x] Commit on `day-01/001-constitution` and open a PR (`Closes #15`, `Part of #1`). Do not merge in Day 01.

**Done when:** the three files are on the branch and in an open PR; no application source code is in the diff.

### Day 02 — Draft the constitution rules ([#16](https://github.com/ahsumon85/agentic-ai-platform/issues/16))

- [x] Rewrite each rule in `spec.md` as one short, testable sentence with a stable ID (C1–C25) and a "How it is checked" column.
- [x] Add the "How we build" rules: one card, one PR, tests green before merge, no live services in CI.
- [x] Name the daily cards that enforce each rule.
- [x] Read the draft as a new contributor and add a Terms list for words that could be misread (seller action, tool result, draft order, handed off, Banglish).

**Done when:** the constitution states the human-confirmation, no-invention, language, handoff, and no-secrets rules, and every rule names the card that enforces it.

### Day 03 — Review the product spec ([#17](https://github.com/ahsumon85/agentic-ai-platform/issues/17))

- [ ] Confirm the two users (seller and customer) are explicit.
- [ ] Confirm the five core jobs, channels (chat API first, Messenger later), and observable success criteria.
- [ ] Adjust the product spec if a later implementer would still have to guess.

**Done when:** `specs/001-constitution/` names the seller, the customer, every core job, and success as observable behavior.

### Day 04 — README, review, merge ([#18](https://github.com/ahsumon85/agentic-ai-platform/issues/18))

- [ ] Add a short Specs / Constitution note to the root README that links these files. Do not rewrite the whole README.
- [ ] Recheck that the PR contains no application code.
- [ ] Read the full diff, merge to `main`, and tick parent #1 acceptance criteria.

**Done when:** the README links to the constitution and product spec; parent #1 is complete.

## Remaining daily cards

Work these in order after parent #1 is merged. The first day of each parent card writes that topic's `spec.md`, `plan.md`, and `tasks.md`.

### Month 1 — Foundation

| Days | Issues | Parent | Task |
| --- | --- | --- | --- |
| 05–10 | #19–#24 | [#2](https://github.com/ahsumon85/agentic-ai-platform/issues/2) | Project skeleton: package, FastAPI `GET /health`, ruff, GitHub Actions CI, Docker, devcontainer, local-run docs. |
| 11–17 | #25–#31 | [#3](https://github.com/ahsumon85/agentic-ai-platform/issues/3) | LLM provider interface, `FakeLLMProvider`, mocked OpenAI and Gemini, factory and missing-key errors. |
| 18–25 | #32–#39 | [#4](https://github.com/ahsumon85/agentic-ai-platform/issues/4) | LangGraph agent loop, tool node, self-check, step limit, in-memory store, `POST /chat`. |
| 26–30 | #40–#44 | #4 buffer | Harden tests, refactor, docs, retrospective, demo. |

### Month 2 — Selling features

| Days | Issues | Parent | Task |
| --- | --- | --- | --- |
| 31–37 | #45–#51 | [#5](https://github.com/ahsumon85/agentic-ai-platform/issues/5) | Sample catalog and FAQ, ingest, fake embedder, retriever with score threshold, empty-result behavior. |
| 38–43 | #52–#57 | [#6](https://github.com/ahsumon85/agentic-ai-platform/issues/6) | Product search and stock/price tools (BDT); enforce no price without a tool. |
| 44–51 | #58–#65 | [#7](https://github.com/ahsumon85/agentic-ai-platform/issues/7) | Order draft, seller confirm/reject, idempotent confirm, decrement stock only after confirm. |
| 52–57 | #66–#71 | [#8](https://github.com/ahsumon85/agentic-ai-platform/issues/8) | Durable conversations, customer memory, scoped order status. |

### Month 3 — Safe, tested, live

| Days | Issues | Parent | Task |
| --- | --- | --- | --- |
| 58–64 | #72–#78 | [#9](https://github.com/ahsumon85/agentic-ai-platform/issues/9) | Bangla/English detection, reply-language policy, bilingual templates, Banglish tests. |
| 65–69 | #79–#83 | [#10](https://github.com/ahsumon85/agentic-ai-platform/issues/10) | Escalation triggers, handoff node, block tools, seller resume APIs. |
| 70–74 | #84–#88 | [#11](https://github.com/ahsumon85/agentic-ai-platform/issues/11) | Input/output guardrails, rate limits, daily cost cap, metrics. |
| 75–79 | #89–#93 | [#12](https://github.com/ahsumon85/agentic-ai-platform/issues/12) | Eval fixtures and runner in CI for the constitution rules; optional live eval is not a required secret-backed check. |
| 80–85 | #94–#99 | [#13](https://github.com/ahsumon85/agentic-ai-platform/issues/13) | Messenger webhook verification, signature check, PSID mapping, Send API stub. |
| 86–90 | #100–#104 | [#14](https://github.com/ahsumon85/agentic-ai-platform/issues/14) | Seller login and dashboard, production deploy, demo video, portfolio write-up. |

## Traceability

The full rule-to-card mapping lives in the Constitution tables in `spec.md`. Summary by parent card:

| Constitution rules | Parent cards |
| --- | --- |
| C1 spec first, C2 one card one PR, C6 definition of done, C7 simplicity | Every card |
| C3 CI green before merge, C4 test-first, C5 no live services in tests | #2, #3, #12 |
| C8–C9 grounded answers, "don't know" on empty retrieval | #5, #10, #12 |
| C10 no price or stock without a tool | #6, #12 |
| C11–C14 draft only, seller confirmation, stock on confirm, no money tools | #7, #14 |
| C15–C16 handoff and stop while handed off | #10, #13 |
| C17–C18 reply language, bilingual templates and evals | #9, #12 |
| C19–C20 no secrets in repo, logs, or CI | #2, #3, #11, #13 |
| C21–C22 data minimisation, own orders only | #5, #8, #13 |
| C23–C24 guardrails, rate limit, step limit, cost cap | #4, #11, #12 |
| C25 observability | #4, #11 |
