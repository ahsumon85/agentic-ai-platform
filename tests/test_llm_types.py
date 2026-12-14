"""Type-level tests for the LLM provider interface, types, and errors (Day 12).

No vendor SDK is installed or called, and no network is used (C5).
"""

import subprocess
import sys
from collections.abc import Sequence

import pytest

from agentic_ai_platform.llm import (
    LLMConfigError,
    LLMError,
    LLMProvider,
    LLMResponse,
    LLMTimeoutError,
    LLMVendorError,
    Message,
    MissingAPIKeyError,
    Role,
    TokenUsage,
)

# --- Messages (R1) ---------------------------------------------------------


@pytest.mark.parametrize(
    ("role", "expected"),
    [
        (Role.SYSTEM, Role.SYSTEM),
        (Role.USER, Role.USER),
        (Role.ASSISTANT, Role.ASSISTANT),
        ("system", Role.SYSTEM),
        ("user", Role.USER),
        ("assistant", Role.ASSISTANT),
    ],
)
def test_message_accepts_each_role(role, expected):
    message = Message(role=role, content="hello")

    assert message.role is expected
    assert message.content == "hello"


def test_role_values_are_the_three_chat_roles():
    assert [r.value for r in Role] == ["system", "user", "assistant"]


def test_message_rejects_unknown_role():
    with pytest.raises(ValueError, match="Unknown message role 'tool'"):
        Message(role="tool", content="x")  # type: ignore[arg-type]


def test_message_is_immutable():
    message = Message(role=Role.USER, content="hi")

    with pytest.raises(AttributeError):
        message.content = "changed"  # type: ignore[misc]


# --- Token usage and responses (R2) ----------------------------------------


def test_token_usage_counts_are_optional():
    assert TokenUsage() == TokenUsage(None, None, None)

    usage = TokenUsage(input_tokens=10, output_tokens=5, total_tokens=15)

    assert (usage.input_tokens, usage.output_tokens, usage.total_tokens) == (10, 5, 15)


def test_response_without_usage_is_valid():
    response = LLMResponse(text="Hi!", model="some-model")

    assert response.text == "Hi!"
    assert response.model == "some-model"
    assert response.usage is None


def test_response_carries_usage_when_reported():
    usage = TokenUsage(input_tokens=3, output_tokens=2, total_tokens=5)

    response = LLMResponse(text="Hi!", model="some-model", usage=usage)

    assert response.usage == usage


# --- Provider interface (R3) -----------------------------------------------


class EchoProvider(LLMProvider):
    """Minimal in-test provider that replies with the last message content."""

    def chat(self, messages: Sequence[Message]) -> LLMResponse:
        return LLMResponse(text=messages[-1].content, model="echo")


def test_abstract_provider_cannot_be_instantiated():
    with pytest.raises(TypeError):
        LLMProvider()  # type: ignore[abstract]


def test_subclass_without_chat_cannot_be_instantiated():
    class Incomplete(LLMProvider):
        pass

    with pytest.raises(TypeError):
        Incomplete()  # type: ignore[abstract]


def test_provider_subclass_is_called_through_the_interface():
    provider: LLMProvider = EchoProvider()
    messages = [
        Message(role=Role.SYSTEM, content="Be brief."),
        Message(role=Role.USER, content="dam koto?"),
    ]

    response = provider.chat(messages)

    assert isinstance(provider, LLMProvider)
    assert response == LLMResponse(text="dam koto?", model="echo")


# --- Errors (R5) -----------------------------------------------------------


@pytest.mark.parametrize(
    "error_cls",
    [LLMConfigError, MissingAPIKeyError, LLMTimeoutError, LLMVendorError],
)
def test_every_provider_error_is_an_llm_error(error_cls):
    assert issubclass(error_cls, LLMError)


def test_missing_key_error_is_a_config_error():
    assert issubclass(MissingAPIKeyError, LLMConfigError)


def test_llm_error_is_an_exception():
    assert issubclass(LLMError, Exception)


def test_catching_base_error_catches_specific_errors():
    with pytest.raises(LLMError):
        raise LLMTimeoutError("vendor call timed out")

    with pytest.raises(LLMError):
        raise MissingAPIKeyError("OPENAI_API_KEY is not set")


@pytest.mark.parametrize(
    "error_cls",
    [
        LLMError,
        LLMConfigError,
        MissingAPIKeyError,
        LLMTimeoutError,
        LLMVendorError,
    ],
)
def test_error_types_are_documented(error_cls):
    assert (error_cls.__doc__ or "").strip()


# --- Importable with no vendor SDK (R4) ------------------------------------


def test_package_imports_without_vendor_sdks():
    """Import the llm package in a fresh interpreter and check no SDK loaded."""
    code = (
        "import sys\n"
        "import agentic_ai_platform.llm\n"
        "import agentic_ai_platform.llm.types\n"
        "import agentic_ai_platform.llm.base\n"
        "import agentic_ai_platform.llm.errors\n"
        "loaded = [m for m in ('openai', 'google.genai', 'google.generativeai') "
        "if m in sys.modules]\n"
        "assert not loaded, loaded\n"
    )

    result = subprocess.run(
        [sys.executable, "-c", code], capture_output=True, text=True, check=False
    )

    assert result.returncode == 0, result.stderr
