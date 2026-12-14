# Spec 003: LLM provider layer

**Card:** [Day 11](https://github.com/ahsumon85/agentic-ai-platform/issues/25) (parent [#3](https://github.com/ahsumon85/agentic-ai-platform/issues/3))
**Status:** Draft
**Type:** Documentation only on Day 11 — no application code until Day 12

This spec follows the [constitution](../001-constitution/spec.md) (rules C1–C25). It names the rules it leans on by ID and must not weaken them. It builds on the [project skeleton](../002-project-skeleton/spec.md) (typed `Settings`, FastAPI app, Ruff, pytest, CI).

## Goal

Add a small LLM provider layer that lets the rest of the app send a chat to OpenAI or Gemini through one narrow interface, and that lets every test use a scripted fake provider. The model vendor becomes a config choice, vendor errors become a few clear error types, and CI never needs a real API key or makes a live model call.

This card does not build the agent, tools, or chat routes. It only provides the "model call" building block that [Card 04](https://github.com/ahsumon85/agentic-ai-platform/issues/4) (agent loop) will use.

## Requirements

### Interface and types

- R1. A message type carries a role (`system`, `user`, or `assistant`) and text content. A chat call takes an ordered list of messages, so a basic system prompt and user / assistant turns are supported.
- R2. A response type carries the reply `text`, the `model` name, and token usage (input, output, total) when the vendor reports it. Usage is optional, so a vendor that omits it still returns a valid response.
- R3. One abstract provider interface defines the chat method. OpenAI, Gemini, and the fake provider all implement it, so callers never depend on a vendor SDK type.
- R4. The interface, message types, response types, and error types are importable without any vendor SDK installed.

### Errors and timeouts

- R5. Provider failures are raised as our own error types: a base provider error, a missing-key error, a timeout error, and a vendor error. Vendor SDK exceptions do not leak to callers.
- R6. Every real provider call has a timeout, taken from settings and passed to the vendor client. A call that exceeds it raises the timeout error.
- R7. When a real provider is chosen and its key is missing or empty, creating or calling it raises the missing-key error with a message that names the missing variable.

### Providers

- R8. `FakeLLMProvider` returns scripted replies in order, records the messages it received so tests can inspect them, and reports fake token usage. It is the default provider in tests.
- R9. The OpenAI provider maps our messages to the OpenAI chat format and reads the reply text, model, and token usage.
- R10. The Gemini provider maps our messages to the Gemini format (system prompt as system instruction; assistant turns as the model role) and reads the reply text, model, and token usage.
- R11. Each vendor SDK is added as a dependency only by the card that implements that provider (Day 14 for OpenAI, Day 15 for Gemini) and is named here so the change traces to this spec (C7).

### Configuration and secrets

- R12. A factory returns the provider named by `LLM_PROVIDER` (`openai`, `gemini`, or `fake`). An unknown value fails with a clear error that names `LLM_PROVIDER` and the allowed values.
- R13. New settings, read through the existing typed `Settings`: `LLM_PROVIDER`, `LLM_MODEL` (optional; each provider has a default model), `LLM_TIMEOUT_SECONDS` (optional, with a default), `OPENAI_API_KEY`, and `GEMINI_API_KEY`.
- R14. API keys are stored so they are not printed by accident (for example Pydantic `SecretStr`), and no log line or error message includes a key value (C20).
- R15. `.env.example` lists the new variables with placeholder values only (C19). The README gains a short note on setting a real key locally in `.env`.

### Scope of the layer

- R16. The layer has no agent graph, tools, or HTTP chat route. A tiny internal helper or hidden dev script is allowed only if it is tested with the fake provider.

## Out of scope

- The LangGraph agent loop, agent state, or tool calling (Card 04).
- A `POST /chat` route or any customer- or seller-facing endpoint.
- Streaming replies to clients. The interface should not block adding streaming later.
- Embeddings and vector search (Card 05).
- Retries, fallback between vendors, prompt caching, or routing across more models than OpenAI and Gemini.
- Token-usage cost accounting and daily cost caps (Card 11).
- Real API calls to OpenAI or Gemini in CI or in default tests (C5).
- Structured logging of requests (C25, Card 04 and later).

## Constitution rules this card must respect

| Rule | What it means here |
| --- | --- |
| C1 | Day 11 adds only `spec.md`, `plan.md`, and `tasks.md` for this topic. Code lands from Day 12. |
| C2 | One daily card, one PR titled `Day NN: …` with `Closes #<card>` and `Part of #3`. |
| C3 | A PR merges only when every CI check passes on its last commit. |
| C4 | Each provider behavior (success, error, timeout, missing key, factory selection) ships with a test that fails without it. |
| C5 | Tests and CI use the fake provider or mocked SDK clients, make no live OpenAI or Gemini call, and pass with no API keys set. |
| C6 | A card is done when its "Done when" boxes are ticked, tests are green, and its PR is merged. |
| C7 | The OpenAI and Gemini SDKs are the only new dependencies, and each is named in R11. |
| C19 | `.env.example` holds placeholders only; real keys live only in a local, gitignored `.env`. |
| C20 | Logs, error messages, and CI output never contain an API key. |
| C23 | Guardrails that stop secret leaks in model output come in Card 11; this card makes sure the provider itself never logs a key. |

## Acceptance criteria

- [ ] Config can select OpenAI or Gemini.
- [ ] A shared interface is used by both real providers and the fake provider.
- [ ] Tests cover success, a vendor error / timeout path, and missing-key behavior using mocks only.
- [ ] CI passes with no LLM API keys set.
- [ ] `.env.example` lists the placeholder variables and the README mentions how to set a real key locally.

## Tests

- Unit tests for the message, response, and error types (Day 12).
- Unit tests for `FakeLLMProvider`: scripted replies in order and recorded messages (Day 13).
- OpenAI provider tests with a mocked client and no key: success, vendor error, timeout (Day 14).
- Gemini provider tests with a mocked client and no key: the same cases as OpenAI (Day 15).
- A test that missing keys raise the missing-key error for each real provider without opening the network (Day 16).
- A test that the factory returns the fake provider under test config and rejects an unknown `LLM_PROVIDER` (Day 16).
- A test that log output and error text never contain a key value (Day 16).
- No live calls to OpenAI or Gemini in CI (C5).

### Manual review

1. Run `ruff check`, `ruff format --check`, and `pytest` with no API keys in the environment and confirm they pass.
2. Optionally set a real key in a local `.env` only, send one prompt through a small script or REPL, and confirm a reply comes back.
3. Confirm logs never print the API key.
4. Confirm `.env.example` has only placeholders for the new variables.
