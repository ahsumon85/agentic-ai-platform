# Plan 003: LLM provider layer

**Card:** [Day 11](https://github.com/ahsumon85/agentic-ai-platform/issues/25) (parent [#3](https://github.com/ahsumon85/agentic-ai-platform/issues/3))
**Status:** Draft
**Type:** Documentation only on Day 11 — a design sketch, not an implementation

## Purpose

This plan turns [spec.md](spec.md) into a small design for Days 12–17. It follows the [constitution](../001-constitution/spec.md) and the modules table in [plan 001](../001-constitution/plan.md) ("LLM providers: common interface; OpenAI, Gemini, and a scripted fake"). Names are proposals; if a name must change, change it in the card that creates it and update these files in the same PR.

## Design

### Layout (created by Days 12–17)

```text
src/agentic_ai_platform/
  config.py                 # Settings gains LLM_PROVIDER, LLM_MODEL, LLM_TIMEOUT_SECONDS, keys (Day 16)
  llm/
    __init__.py             # public exports: types, interface, errors, fake, factory
    types.py                # Role, Message, TokenUsage, LLMResponse (Day 12)
    base.py                 # LLMProvider abstract interface (Day 12)
    errors.py               # LLMError, LLMConfigError, MissingAPIKeyError, LLMTimeoutError, LLMVendorError (Day 12)
    fake.py                 # FakeLLMProvider (Day 13)
    openai_provider.py      # OpenAIProvider (Day 14)
    gemini_provider.py      # GeminiProvider (Day 15)
    factory.py              # create_llm_provider(settings) (Day 16)
tests/
  test_llm_types.py
  test_llm_fake.py
  test_llm_openai.py
  test_llm_gemini.py
  test_llm_factory.py
.env.example                # gains placeholder LLM variables (Day 16)
README.md                   # gains a short note on setting a real key locally (Day 17)
```

No `agent/`, `api/` chat route, or tool code is added in this card (R16).

### Modules

| Module | Responsibility | Card |
| --- | --- | --- |
| `llm/types.py` | `Message` with role `system` / `user` / `assistant` and content; `TokenUsage` (optional counts); `LLMResponse` with `text`, `model`, and optional `usage` | Day 12 |
| `llm/base.py` | Abstract `LLMProvider` with `chat(messages) -> LLMResponse` | Day 12 |
| `llm/errors.py` | Error hierarchy so callers catch our errors, never vendor SDK exceptions | Day 12 |
| `llm/fake.py` | `FakeLLMProvider` with scripted replies, a record of received messages, and fake usage | Day 13 |
| `llm/openai_provider.py` | Maps messages to OpenAI chat completions; reads text, model, usage; maps SDK errors | Day 14 |
| `llm/gemini_provider.py` | Maps messages to Gemini contents and system instruction; reads text, model, usage; maps SDK errors | Day 15 |
| `llm/factory.py` | Chooses `openai`, `gemini`, or `fake` from `Settings`; raises on missing key or unknown name | Day 16 |
| `config.py` | New optional LLM settings; keys as secret values | Day 16 |

### Interface sketch

```python
class LLMProvider(ABC):
    @abstractmethod
    def chat(self, messages: Sequence[Message]) -> LLMResponse: ...
```

The method is synchronous, matching the simple request/response use of this card. Async or streaming variants can be added later without changing the message and response types.

### Errors

| Error | Raised when |
| --- | --- |
| `LLMError` | Base class for every provider error |
| `LLMConfigError` | `LLM_PROVIDER` is set to an unknown value |
| `MissingAPIKeyError` | The chosen real provider has no key (message names the variable, never a value) |
| `LLMTimeoutError` | The vendor call exceeds `LLM_TIMEOUT_SECONDS` |
| `LLMVendorError` | The vendor returns an error (auth failure, rate limit, server error, bad response) |

### Data flow

```text
Settings (LLM_PROVIDER, LLM_MODEL, LLM_TIMEOUT_SECONDS, OPENAI_API_KEY / GEMINI_API_KEY)
    → create_llm_provider(settings)
    → OpenAIProvider | GeminiProvider | FakeLLMProvider   (all implement LLMProvider)
Caller (later: agent loop)
    → provider.chat([system, user, assistant, ...])
    → LLMResponse(text, model, usage?)
    → or MissingAPIKeyError / LLMTimeoutError / LLMVendorError
```

### Vendor mapping

| Our type | OpenAI | Gemini |
| --- | --- | --- |
| `system` message | system message | system instruction |
| `user` message | user message | user content |
| `assistant` message | assistant message | model content |
| Reply text | first choice message content | response text |
| Token usage | prompt / completion / total tokens | usage metadata |

Exact SDK class and method names are chosen in Day 14 and Day 15 against the installed SDK version.

### Lazy imports

`llm/__init__.py`, `types.py`, `base.py`, and `errors.py` never import a vendor SDK, so they work without the SDKs installed (R4). The factory imports a vendor provider only when that provider is selected, and each vendor module imports its SDK itself.

### Settings and secrets

- `LLM_PROVIDER`: `openai`, `gemini`, or `fake`. Tests set `fake`.
- `LLM_MODEL`: optional; each provider supplies a default when unset.
- `LLM_TIMEOUT_SECONDS`: optional, default chosen in Day 16.
- `OPENAI_API_KEY`, `GEMINI_API_KEY`: optional at app startup, required only when that provider is chosen, stored as secret values.
- `.env.example` shows placeholders such as `your-openai-api-key-here`, never a real key (C19).
- The skeleton still starts with no LLM key, because `/health` does not use a provider.

### Testing strategy

- Tests construct providers directly or pass explicit `Settings`, and never read a real key.
- Vendor providers accept an injected client (or have their client replaced in the test), so tests use a mock that returns canned responses or raises SDK errors.
- Tests use `monkeypatch` to clear LLM environment variables, proving CI-like conditions with no keys.
- No test opens a network connection (C5).

## Risks

| Risk | Why it matters | Mitigation |
| --- | --- | --- |
| A real key is committed or printed | Account abuse and cost; breaks C19, C20 | Secret-typed settings, placeholders in `.env.example`, a no-key-in-logs test on Day 16 |
| A test calls a live vendor | Cost and flaky CI; breaks C5 | Injected or mocked clients; fake provider by default; run tests with keys unset |
| Vendor SDK exceptions leak to callers | Later cards must know each SDK's errors | Map every SDK failure to our error types |
| Importing the package requires vendor SDKs | Day 12 must import with no SDK installed | Lazy imports of vendor modules |
| OpenAI and Gemini drift apart in behavior | Callers see different results per vendor | Same interface tests for both providers (Day 15) |
| A hung vendor call blocks a request forever | Slow or stuck turns | Timeout on every real call, mapped to `LLMTimeoutError` |
| Scope grows into agent or chat routes | Breaks C7 and R16 | Out-of-scope list in the spec; one card, one PR |

## Delivery for this card

- Add the three files under `specs/003-llm-provider/` and nothing else (C1).
- Commit on `day-11/003-llm-provider` and open a PR to `main` titled `Day 11: …` with `Closes #25` and `Part of #3`.
- Days 12–16 add code and tests; Day 17 adds the README note, ticks parent #3, and merges.
