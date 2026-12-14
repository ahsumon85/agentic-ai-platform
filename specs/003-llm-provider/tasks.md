# Tasks 003: LLM provider layer

**Card:** [Day 11](https://github.com/ahsumon85/agentic-ai-platform/issues/25) (parent [#3](https://github.com/ahsumon85/agentic-ai-platform/issues/3))
**Status:** Draft

This checklist maps [spec.md](spec.md) and [plan.md](plan.md) to the daily cards for parent #3. Each card follows the [constitution](../001-constitution/spec.md): one card, one PR, tests green before merge.

## Acceptance for a task

A task is done when its outputs exist on the card's branch, they match the spec and the constitution, and the tests named on the card are green in CI.

## Parent #3 — LLM provider layer

### Day 11 — Write the spec files ([#25](https://github.com/ahsumon85/agentic-ai-platform/issues/25))

- [x] Read parent [#3](https://github.com/ahsumon85/agentic-ai-platform/issues/3) (scope, out of scope, acceptance criteria).
- [x] Write `specs/003-llm-provider/spec.md`.
- [x] Write `specs/003-llm-provider/plan.md`.
- [x] Write `specs/003-llm-provider/tasks.md` (this checklist).
- [x] Commit on `day-11/003-llm-provider`.

**Done when:** all three files exist and are committed; `tasks.md` matches the remaining Day cards; no application code is in the diff. Enforces C1.

### Day 12 — Provider interface and message/response types ([#26](https://github.com/ahsumon85/agentic-ai-platform/issues/26))

- [ ] Define message types (system, user, assistant) and a response type with text, model, and token usage (R1, R2).
- [ ] Define an abstract provider with a chat method (R3).
- [ ] Define error types: missing key, timeout, vendor error (R5).
- [ ] Add type-level unit tests.

**Done when:** the interface and types are importable with no vendor SDK installed (R4); error types exist and are documented.

### Day 13 — `FakeLLMProvider` with scripted replies ([#27](https://github.com/ahsumon85/agentic-ai-platform/issues/27))

- [ ] Implement a fake provider that returns scripted replies in order (R8).
- [ ] Let it record the messages it received so tests can assert on them (R8).
- [ ] Let it report fake token usage (R8).
- [ ] Write tests for the fake itself.

**Done when:** scripted replies come back in order; received messages can be inspected in tests. Enforces C5.

### Day 14 — OpenAI provider, mocked in tests ([#28](https://github.com/ahsumon85/agentic-ai-platform/issues/28))

- [ ] Add the OpenAI SDK dependency (R11).
- [ ] Implement the chat method: map messages, read text and token usage (R9).
- [ ] Apply the timeout and map timeouts and vendor errors to our error types (R5, R6).
- [ ] Test with a mocked client and no key.

**Done when:** success, error, and timeout paths are tested with mocks; no network call happens in tests. Enforces C4, C5.

### Day 15 — Gemini provider, mocked in tests ([#29](https://github.com/ahsumon85/agentic-ai-platform/issues/29))

- [ ] Add the Gemini SDK dependency (R11).
- [ ] Implement the chat method with the same message mapping and usage reporting (R10).
- [ ] Map errors to our error types (R5, R6).
- [ ] Test with a mocked client and no key.

**Done when:** Gemini passes the same interface tests as OpenAI; no network call happens in tests. Enforces C4, C5.

### Day 16 — Factory, config selection, missing-key errors ([#30](https://github.com/ahsumon85/agentic-ai-platform/issues/30))

- [ ] Add a factory that returns openai, gemini, or fake from settings (R12, R13).
- [ ] Raise a clear error when the chosen real provider has no key (R7).
- [ ] Make sure logs never include keys, and add a test (R14).
- [ ] Add placeholder variables to `.env.example` (R15).

**Done when:** the factory returns the fake provider under test config; missing-key errors are tested without opening the network. Enforces C19, C20.

### Day 17 — Docs, full test run, merge ([#31](https://github.com/ahsumon85/agentic-ai-platform/issues/31))

- [ ] Run `ruff check`, `ruff format --check`, and `pytest` with no API keys.
- [ ] Walk through the manual test steps in parent #3.
- [ ] Add a README note on setting a real key locally in `.env` (R15).
- [ ] Tick every acceptance criterion on parent #3 that now passes.
- [ ] Open the pull request for this card, review the diff yourself, and wait for CI to go green.
- [ ] Merge with a normal merge and delete the branch.

**Done when:** CI passes with no LLM keys set; the PR is merged and parent #3 criteria are ticked. Enforces C2, C5, C6.

## Traceability

| Spec requirement | Card |
| --- | --- |
| R1–R4 interface, messages, response, no-SDK import | Day 12 |
| R5 error types | Day 12, Day 14, Day 15 |
| R8 fake provider | Day 13 |
| R6, R9, R11 OpenAI provider, timeouts | Day 14 |
| R6, R10, R11 Gemini provider | Day 15 |
| R7, R12–R14 factory, settings, missing key, no key in logs | Day 16 |
| R15 `.env.example` placeholders | Day 16 |
| R15 README note on a real key | Day 17 |
| R16 no agent, tools, or chat route | Every card; checked on Day 17 |
