# Spec 001: Constitution and product spec

**Card:** [Day 01](https://github.com/ahsumon85/agentic-ai-platform/issues/15) (parent [#1](https://github.com/ahsumon85/agentic-ai-platform/issues/1))
**Status:** Draft
**Type:** Documentation only — no application code

## Goal

Define the non-negotiable rules this repository must follow, and the product the later cards will build: a sales and support AI agent for a Bangladesh-based small seller who talks to customers on a Facebook Page (f-commerce).

The constitution is the set of rules every later card must cite and obey. The product spec names the users, the jobs the agent may do, the jobs it must never do on its own, the channels, and what success looks like.

## Constitution

Every rule below is one short sentence that a test, eval, or review check can prove true or false. Each rule names the daily cards that enforce it. Every card must still respect every rule, even when it is not listed.

Rule IDs (`C1`–`C25`) are stable. Later specs, tests, and PRs cite them, for example "enforces C10".

### Terms

- **Seller:** the one shop owner who runs the Facebook Page. The only person who can confirm orders or resume the agent.
- **Customer:** anyone who messages the shop through the chat API or Messenger.
- **Tool result:** data returned by a catalog, FAQ, stock/price, or order tool during the current turn. The model's own memory is never a tool result.
- **Draft order:** an order in `pending` status that the agent created and the seller has not acted on.
- **Seller action:** a request made by the authenticated seller (API, later dashboard). Nothing the agent or a customer sends counts as a seller action.
- **Handed off:** a conversation state in which the seller owns the conversation and the agent waits.
- **State-changing tool:** any tool that creates or changes an order, stock, customer record, or sends a message outside the reply.
- **Banglish:** Bangla written in Latin letters, for example "dam koto?".

### How we build

| ID | Rule | How it is checked | Enforced by |
| --- | --- | --- | --- |
| C1 | Every topic merges `specs/0NN-<slug>/spec.md`, `plan.md`, and `tasks.md` before any application code for that topic. | The first daily card of each parent card adds only those three files. | Day 01 [#15](https://github.com/ahsumon85/agentic-ai-platform/issues/15), Day 05 [#19](https://github.com/ahsumon85/agentic-ai-platform/issues/19), Day 11 [#25](https://github.com/ahsumon85/agentic-ai-platform/issues/25), Day 18 [#32](https://github.com/ahsumon85/agentic-ai-platform/issues/32), Day 31 [#45](https://github.com/ahsumon85/agentic-ai-platform/issues/45), Day 38 [#52](https://github.com/ahsumon85/agentic-ai-platform/issues/52), Day 44 [#58](https://github.com/ahsumon85/agentic-ai-platform/issues/58), Day 52 [#66](https://github.com/ahsumon85/agentic-ai-platform/issues/66), Day 58 [#72](https://github.com/ahsumon85/agentic-ai-platform/issues/72), Day 65 [#79](https://github.com/ahsumon85/agentic-ai-platform/issues/79), Day 70 [#84](https://github.com/ahsumon85/agentic-ai-platform/issues/84), Day 75 [#89](https://github.com/ahsumon85/agentic-ai-platform/issues/89), Day 80 [#94](https://github.com/ahsumon85/agentic-ai-platform/issues/94), Day 86 [#100](https://github.com/ahsumon85/agentic-ai-platform/issues/100) |
| C2 | Each daily card lands in exactly one PR titled `Day NN: …` that says `Closes #<card>`, and the next card starts only after that PR is merged. | Each merged PR closes exactly one daily issue; no two day branches are open at once. | Every card; checked on each closing card (Day 04 [#18](https://github.com/ahsumon85/agentic-ai-platform/issues/18), Day 10 [#24](https://github.com/ahsumon85/agentic-ai-platform/issues/24), Day 17 [#31](https://github.com/ahsumon85/agentic-ai-platform/issues/31), Day 25 [#39](https://github.com/ahsumon85/agentic-ai-platform/issues/39), …) |
| C3 | A PR merges only when every CI check (Ruff, type check, pytest, and later evals) passes on its last commit. | Branch protection or review: no merge with a red or missing check. | Day 08 [#22](https://github.com/ahsumon85/agentic-ai-platform/issues/22), Day 78 [#92](https://github.com/ahsumon85/agentic-ai-platform/issues/92) |
| C4 | Every new behavior ships with a test or eval case that fails without the change. | Review: reverting the change makes the new test fail. | Day 07 [#21](https://github.com/ahsumon85/agentic-ai-platform/issues/21) onward; Day 24 [#38](https://github.com/ahsumon85/agentic-ai-platform/issues/38), Day 50 [#64](https://github.com/ahsumon85/agentic-ai-platform/issues/64), Day 76 [#90](https://github.com/ahsumon85/agentic-ai-platform/issues/90) |
| C5 | Default tests and CI make no network calls to real LLM, embedding, payment, or Facebook APIs. | CI runs with no API keys set and still passes. | Day 13 [#27](https://github.com/ahsumon85/agentic-ai-platform/issues/27), Day 14 [#28](https://github.com/ahsumon85/agentic-ai-platform/issues/28), Day 15 [#29](https://github.com/ahsumon85/agentic-ai-platform/issues/29), Day 34 [#48](https://github.com/ahsumon85/agentic-ai-platform/issues/48), Day 84 [#98](https://github.com/ahsumon85/agentic-ai-platform/issues/98), Day 78 [#92](https://github.com/ahsumon85/agentic-ai-platform/issues/92) |
| C6 | A card is done only when its "Done when" boxes are ticked, its tests are green, its manual steps were run, and its PR is merged to `main`. | The closing card's PR body lists each item as done. | Every closing card |
| C7 | A PR adds a dependency, service, or feature only when its card's spec names it. | Review: every new entry in `pyproject.toml` or `docker-compose.yml` traces to a spec line. | Every card; Day 27 [#41](https://github.com/ahsumon85/agentic-ai-platform/issues/41) refactor |

### Grounded answers

| ID | Rule | How it is checked | Enforced by |
| --- | --- | --- | --- |
| C8 | Every product, policy, delivery, or discount fact in a reply comes from a tool result in the same turn. | Eval: a question about a product that is not in the catalog gets no invented facts. | Day 35 [#49](https://github.com/ahsumon85/agentic-ai-platform/issues/49), Day 36 [#50](https://github.com/ahsumon85/agentic-ai-platform/issues/50), Day 76 [#90](https://github.com/ahsumon85/agentic-ai-platform/issues/90) |
| C9 | When no catalog or FAQ result passes the score threshold, the agent says it does not know or hands off, and states no product facts. | Test: empty retrieval produces the "don't know" or handoff path. | Day 35 [#49](https://github.com/ahsumon85/agentic-ai-platform/issues/49), Day 36 [#50](https://github.com/ahsumon85/agentic-ai-platform/issues/50), Day 66 [#80](https://github.com/ahsumon85/agentic-ai-platform/issues/80) |
| C10 | Every price or stock quantity in a reply equals a stock/price tool result from the same turn, and prices are in BDT (৳). | Test: a reply with a number not present in the tool result fails the check. | Day 41 [#55](https://github.com/ahsumon85/agentic-ai-platform/issues/55), Day 42 [#56](https://github.com/ahsumon85/agentic-ai-platform/issues/56), Day 76 [#90](https://github.com/ahsumon85/agentic-ai-platform/issues/90) |

### Orders and money

| ID | Rule | How it is checked | Enforced by |
| --- | --- | --- | --- |
| C11 | The agent can create an order only in `pending` status. | Test: the draft-order tool never returns any other status. | Day 45 [#59](https://github.com/ahsumon85/agentic-ai-platform/issues/59), Day 47 [#61](https://github.com/ahsumon85/agentic-ai-platform/issues/61) |
| C12 | Only a seller action moves an order from `pending` to `confirmed` or `rejected`. | Graph test: no agent or customer path reaches `confirmed`. | Day 48 [#62](https://github.com/ahsumon85/agentic-ai-platform/issues/62), Day 50 [#64](https://github.com/ahsumon85/agentic-ai-platform/issues/64), Day 88 [#102](https://github.com/ahsumon85/agentic-ai-platform/issues/102) |
| C13 | Stock is decremented only when the seller confirms, and confirming the same order twice decrements it once. | Test: stock is unchanged after a draft and drops once after two confirms. | Day 49 [#63](https://github.com/ahsumon85/agentic-ai-platform/issues/63) |
| C14 | The agent has no tool that changes, cancels, refunds, or takes payment for an order. | Test: the tool registry contains no such tool. | Day 45 [#59](https://github.com/ahsumon85/agentic-ai-platform/issues/59), Day 50 [#64](https://github.com/ahsumon85/agentic-ai-platform/issues/64) |

### Handoff

| ID | Rule | How it is checked | Enforced by |
| --- | --- | --- | --- |
| C15 | The conversation is handed off when the agent is unsure, the request is out of scope, the customer is upset, or the customer asks for a person. | Test: each trigger in the handoff spec moves the conversation to handed off. | Day 66 [#80](https://github.com/ahsumon85/agentic-ai-platform/issues/80), Day 67 [#81](https://github.com/ahsumon85/agentic-ai-platform/issues/81) |
| C16 | While a conversation is handed off, the agent runs no state-changing tool until the seller resumes it. | Test: a draft-order call during handoff is refused. | Day 67 [#81](https://github.com/ahsumon85/agentic-ai-platform/issues/81), Day 68 [#82](https://github.com/ahsumon85/agentic-ai-platform/issues/82), Day 84 [#98](https://github.com/ahsumon85/agentic-ai-platform/issues/98) |

### Language

| ID | Rule | How it is checked | Enforced by |
| --- | --- | --- | --- |
| C17 | The agent replies in the language of the customer's latest message: Bangla, English, or Banglish as spec 009 defines. | Test: Bangla in, Bangla out; English in, English out; Banglish cases per spec 009. | Day 59 [#73](https://github.com/ahsumon85/agentic-ai-platform/issues/73), Day 60 [#74](https://github.com/ahsumon85/agentic-ai-platform/issues/74), Day 63 [#77](https://github.com/ahsumon85/agentic-ai-platform/issues/77) |
| C18 | Every customer-facing template and every core policy eval exists in both Bangla and English. | Test: each template key has a `bn` and an `en` value. | Day 61 [#75](https://github.com/ahsumon85/agentic-ai-platform/issues/75), Day 62 [#76](https://github.com/ahsumon85/agentic-ai-platform/issues/76), Day 76 [#90](https://github.com/ahsumon85/agentic-ai-platform/issues/90) |

### Secrets, privacy, and safety

| ID | Rule | How it is checked | Enforced by |
| --- | --- | --- | --- |
| C19 | No real API key, token, password, or webhook secret is ever committed; `.env.example` holds placeholders only. | `.env` is gitignored; review and a secret scan find no real values. | Day 06 [#20](https://github.com/ahsumon85/agentic-ai-platform/issues/20), Day 08 [#22](https://github.com/ahsumon85/agentic-ai-platform/issues/22), Day 16 [#30](https://github.com/ahsumon85/agentic-ai-platform/issues/30), Day 81 [#95](https://github.com/ahsumon85/agentic-ai-platform/issues/95), Day 82 [#96](https://github.com/ahsumon85/agentic-ai-platform/issues/96) |
| C20 | Logs and CI output never contain a secret value or a full customer message payload by default. | Test: log records for a chat turn contain ids, not keys or raw messages. | Day 08 [#22](https://github.com/ahsumon85/agentic-ai-platform/issues/22), Day 74 [#88](https://github.com/ahsumon85/agentic-ai-platform/issues/88) |
| C21 | The app stores only a customer's name, phone, address, language, and order history, and no real customer data is committed. | Review of the schema; sample data is fictional. | Day 32 [#46](https://github.com/ahsumon85/agentic-ai-platform/issues/46), Day 53 [#67](https://github.com/ahsumon85/agentic-ai-platform/issues/67), Day 55 [#69](https://github.com/ahsumon85/agentic-ai-platform/issues/69) |
| C22 | A customer can read the status of only their own orders. | Test: asking for another customer's order id returns not found. | Day 56 [#70](https://github.com/ahsumon85/agentic-ai-platform/issues/70), Day 83 [#97](https://github.com/ahsumon85/agentic-ai-platform/issues/97) |
| C23 | Input and output guardrails block abuse, prompt-injection attempts, system-prompt or secret leaks, and legal, medical, or financial advice. | Eval fixtures for each blocked category. | Day 71 [#85](https://github.com/ahsumon85/agentic-ai-platform/issues/85), Day 74 [#88](https://github.com/ahsumon85/agentic-ai-platform/issues/88), Day 76 [#90](https://github.com/ahsumon85/agentic-ai-platform/issues/90) |
| C24 | A customer over the rate limit gets HTTP 429, a turn stops at the step limit, and no LLM call is made after the daily cost cap is reached. | Tests for each limit with a fake clock and fake provider. | Day 22 [#36](https://github.com/ahsumon85/agentic-ai-platform/issues/36), Day 72 [#86](https://github.com/ahsumon85/agentic-ai-platform/issues/86), Day 73 [#87](https://github.com/ahsumon85/agentic-ai-platform/issues/87) |
| C25 | Every request, agent step, tool call, handoff, and error writes a structured log line with a request or conversation id. | Test: one chat turn produces log lines that share one id. | Day 23 [#37](https://github.com/ahsumon85/agentic-ai-platform/issues/37), Day 74 [#88](https://github.com/ahsumon85/agentic-ai-platform/issues/88) |

### Scope of version 1

Version 1 serves exactly one seller and one Facebook Page; there is no tenant id in the data model. This is checked on Day 06 [#20](https://github.com/ahsumon85/agentic-ai-platform/issues/20) (settings), Day 53 [#67](https://github.com/ahsumon85/agentic-ai-platform/issues/67) (schema), and Day 87 [#101](https://github.com/ahsumon85/agentic-ai-platform/issues/101) (single-seller login).

## Product spec

### Users

- **Seller (admin).** A Bangladesh-based small f-commerce seller. They own the catalog and FAQ, confirm or reject draft orders, check order status, take over a conversation after a handoff, and later use a simple dashboard.
- **Customer.** A person talking to the shop — first through a chat API, later through the Facebook Page's Messenger. They ask about products, prices, and stock, place orders, and check status. They may write in Bangla, English, or a mix.

### Core jobs

1. **Answer product and FAQ questions** from the seller's catalog and FAQ only.
2. **Look up stock and price** in BDT through tools, never by inventing a number.
3. **Take an order** as a draft, then wait for the seller to confirm or reject it.
4. **Report order status** for the customer's own order.
5. **Hand off to the seller** when the agent should not decide on its own.

### Channels

- **Now (later foundation cards):** an HTTP chat API (for example `POST /chat`) that a developer or the seller can exercise locally.
- **Later:** Facebook Messenger via a webhook ([Card 13](https://github.com/ahsumon85/agentic-ai-platform/issues/13)).
- **Seller tools:** confirmation and handoff APIs, then a small admin dashboard ([Card 14](https://github.com/ahsumon85/agentic-ai-platform/issues/14)).

The agent core must stay channel-agnostic: Messenger is an adapter, not the brain.

### Success

Success is observable behavior, not a marketing claim:

- A typical product question gets a correct, polite reply grounded in the catalog or FAQ, in the customer's language.
- If stock or price is stated, a test can show it came from a tool result.
- A draft order stays pending until the seller confirms; no confirm path exists that skips the seller.
- When the agent is unsure or the customer is upset, the conversation is handed off and state-changing tools stop.
- The default test path runs without real paid APIs or real Facebook calls.

### Product requirements

- Stack for later cards: Python, FastAPI, and LangGraph, with an LLM provider layer that can be faked in tests (OpenAI and Gemini come later).
- Currency and locale: BDT; Bangladesh-oriented copy and examples; Bangla and English.
- The seller remains the authority on orders, money, and exceptions.

### Out of scope

**This card (Days 01–04):** application code, CI, Docker, a running API, Messenger integration, payments, shipping, a real product catalog, or a vector database.

**Product non-goals for version 1:**

- Multi-seller or multi-Page tenancy, or a public marketplace.
- Other channels (WhatsApp, Instagram, phone) in v1.
- Automatic payment capture, refunds, or disbursement.
- Shipping-carrier booking or tracking integrations.
- Custom model training, or using customer chats to train public models.
- Autonomous discounts, price changes, or policy exceptions.
- Legal, medical, or financial advice.

## Governance

- Later specs must cite this constitution and must not weaken a rule in a feature pull request. Changing a rule requires a dedicated docs PR that updates these files and explains why.
- Default branch is `main`. Branch names follow `day-NN/0NN-<slug>`. Pull request titles follow `Day NN: …`. The PR body references `Closes #<daily-issue>` and `Part of #<parent-card>`.
- No application source code ships in the pull request that lands this card.

## Acceptance criteria

- [ ] `specs/001-constitution/spec.md`, `plan.md`, and `tasks.md` exist in the repository.
- [ ] The constitution states the human-confirmation, no-invention, language, handoff, no-secrets, privacy, simplicity, observability, and one-card-one-PR rules.
- [ ] Each constitution rule is one short testable sentence with a stated check, and names the daily cards that enforce it.
- [ ] The product spec names the seller, the customer, the five core jobs, the channels (chat API first, Messenger later), and observable success.
- [ ] `tasks.md` maps remaining work to the 90 daily cards.
- [ ] No application source code is added in this pull request.

The README link to these files is intentionally left to [Day 04](https://github.com/ahsumon85/agentic-ai-platform/issues/18).

## Tests

No automated tests are required for this docs-only card. Do not add CI that calls real LLM or Facebook APIs.

### Manual review

1. Read this file and the product spec end to end.
2. Confirm a later implementer would know what "human confirmation" and "do not invent stock" require, without asking.
3. Confirm `plan.md` and `tasks.md` agree with this spec and with the 90-day roadmap.
