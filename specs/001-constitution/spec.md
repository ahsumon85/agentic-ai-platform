# Spec 001: Constitution and product spec

**Card:** [Day 01](https://github.com/ahsumon85/agentic-ai-platform/issues/15) (parent [#1](https://github.com/ahsumon85/agentic-ai-platform/issues/1))
**Status:** Draft
**Type:** Documentation only — no application code

## Goal

Define the non-negotiable rules this repository must follow, and the product the later cards will build: a sales and support AI agent for a Bangladesh-based small seller who talks to customers on a Facebook Page (f-commerce).

The constitution is the set of rules every later card must cite and obey. The product spec names the users, the jobs the agent may do, the jobs it must never do on its own, the channels, and what success looks like.

## Constitution

Each rule is a short, testable statement. The card in parentheses is the primary place the rule is implemented or enforced. Every card must still respect every rule.

### Delivery

1. **Spec first.** Every card writes `specs/0NN-<slug>/spec.md`, `plan.md`, and `tasks.md` before application code for that topic. (Every parent card's first day; this card establishes the pattern.)
2. **One card, one pull request.** Work one card at a time. Open a single PR for that card. Do not start the next card until the current one is reviewed, tested, and merged. (Every card.)
3. **Test-first behavior.** New behavior ships with automated tests (or eval fixtures) that describe the rule and can fail before the change is accepted. Tests must not call real LLM, payment, or Facebook APIs. (From [Card 02](https://github.com/ahsumon85/agentic-ai-platform/issues/2) onward; evals in [Card 12](https://github.com/ahsumon85/agentic-ai-platform/issues/12).)
4. **Definition of done.** A card is done only when its scoped work is complete, the tests it requires are green, its manual test steps have been followed, any docs it names are updated, and the PR is reviewed and merged to `main`. (Every card's closing day.)

### Product behavior

5. **Audience.** The agent serves one Bangladesh-based small online seller on a Facebook Page, and the customers who message that shop. (This spec; all later cards.)
6. **Grounded answers only.** The agent may answer product and policy questions only from the seller's catalog and FAQ. It must not invent stock, price, policy, delivery promises, discounts, or product facts. If the source has no answer, it says it does not know or hands off. ([Card 05](https://github.com/ahsumon85/agentic-ai-platform/issues/5), [Card 06](https://github.com/ahsumon85/agentic-ai-platform/issues/6), [Card 12](https://github.com/ahsumon85/agentic-ai-platform/issues/12).)
7. **No stock or price without a tool.** A customer-facing reply that states a price or a stock quantity must come from a catalog/stock tool result, not from the model's memory. Prices are in Bangladeshi Taka (BDT). ([Card 06](https://github.com/ahsumon85/agentic-ai-platform/issues/6).)
8. **Human confirmation for orders and money.** The agent may draft an order. Creating a confirmed order, changing or cancelling one, capturing payment, or decrementing stock requires explicit confirmation by the seller. The agent must never treat its own draft as confirmed. ([Card 07](https://github.com/ahsumon85/agentic-ai-platform/issues/7).)
9. **Handoff when unsure or upset.** When the agent is unsure, the request is out of scope, or the customer is upset, it must hand off to the seller and must not run further tools that change state until the seller resumes it. ([Card 10](https://github.com/ahsumon85/agentic-ai-platform/issues/10).)
10. **Bilingual quality.** The agent supports Bangla and English and replies in the customer's language, including mixed or romanized Bangla (Banglish) as later cards specify. Both languages are first-class; English-only quality is not enough. ([Card 09](https://github.com/ahsumon85/agentic-ai-platform/issues/9).)

### Safety, privacy, and operations

11. **Privacy of customer data.** Collect only what a job needs (for example name, phone, address, language, order history). Do not commit customer data or message transcripts to the repository. Do not log secrets or full personal payloads by default. Customer data belongs to this seller's shop and is not used to train public models from this project. ([Card 08](https://github.com/ahsumon85/agentic-ai-platform/issues/8), [Card 11](https://github.com/ahsumon85/agentic-ai-platform/issues/11), [Card 14](https://github.com/ahsumon85/agentic-ai-platform/issues/14).)
12. **No secrets in the repo or CI.** Real API keys, access tokens, and webhook secrets must never appear in the repository, committed fixtures, or CI logs. Only placeholder values in `.env.example` are committed. ([Card 02](https://github.com/ahsumon85/agentic-ai-platform/issues/2), [Card 03](https://github.com/ahsumon85/agentic-ai-platform/issues/3), [Card 13](https://github.com/ahsumon85/agentic-ai-platform/issues/13).)
13. **Simplicity.** Prefer a small, readable design. Do not add a dependency, service, or feature unless a card's spec requires it. Version 1 is one seller and one Page. (Every card.)
14. **Observability.** Requests, agent steps, tool calls, handoffs, and errors are traceable with request or conversation identifiers and structured logs, without dumping secrets or unnecessary personal data. ([Card 04](https://github.com/ahsumon85/agentic-ai-platform/issues/4), [Card 11](https://github.com/ahsumon85/agentic-ai-platform/issues/11).)
15. **Guardrails and cost caps.** Input and output must be filtered for abuse and leakage. Per-customer rate limits and a daily LLM cost cap must be enforceable. The agent must not give legal, medical, or financial advice, or invent refund or legal commitments. ([Card 11](https://github.com/ahsumon85/agentic-ai-platform/issues/11).)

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
- [ ] Each constitution rule is a short testable sentence and names a later card that enforces it.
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
