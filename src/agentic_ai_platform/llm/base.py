"""The abstract provider interface every LLM provider implements (R3)."""

from abc import ABC, abstractmethod
from collections.abc import Sequence

from agentic_ai_platform.llm.types import LLMResponse, Message


class LLMProvider(ABC):
    """One narrow interface for sending a chat to a model.

    OpenAI, Gemini, and the fake provider all implement this interface, so
    callers depend only on it and never on a vendor SDK type.

    Failures are raised as `agentic_ai_platform.llm.errors.LLMError`
    subclasses, never as vendor SDK exceptions.

    The method is synchronous. Async or streaming variants can be added later
    without changing the message and response types.
    """

    @abstractmethod
    def chat(self, messages: Sequence[Message]) -> LLMResponse:
        """Send an ordered list of messages and return the model's reply."""
