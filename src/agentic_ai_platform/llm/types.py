"""Message, token usage, and response types for the LLM provider layer.

These types are plain standard-library dataclasses. They do not depend on any
vendor SDK, so callers never see a vendor type (spec 003 R1-R4).
"""

from dataclasses import dataclass
from enum import StrEnum


class Role(StrEnum):
    """Who wrote a message in a chat."""

    SYSTEM = "system"
    USER = "user"
    ASSISTANT = "assistant"


@dataclass(frozen=True, slots=True)
class Message:
    """One chat message: a role and its text content (R1).

    A chat call takes an ordered sequence of messages, for example a system
    prompt followed by alternating user and assistant turns.

    A string role such as `"user"` is converted to `Role`. Any other role
    raises `ValueError`.
    """

    role: Role
    content: str

    def __post_init__(self) -> None:
        try:
            role = Role(self.role)
        except ValueError:
            allowed = ", ".join(r.value for r in Role)
            raise ValueError(
                f"Unknown message role {self.role!r}; expected one of: {allowed}"
            ) from None
        object.__setattr__(self, "role", role)


@dataclass(frozen=True, slots=True)
class TokenUsage:
    """Token counts reported by a vendor (R2).

    Every count is optional, because a vendor may report only some of them.
    """

    input_tokens: int | None = None
    output_tokens: int | None = None
    total_tokens: int | None = None


@dataclass(frozen=True, slots=True)
class LLMResponse:
    """The result of one chat call: reply text, model name, and usage (R2).

    `usage` is `None` when the vendor does not report token usage.
    """

    text: str
    model: str
    usage: TokenUsage | None = None
