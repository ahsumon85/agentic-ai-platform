"""LLM provider layer: vendor-neutral types, interface, and errors.

Nothing in this package imports a vendor SDK, so it can be imported with no
SDK installed (spec 003 R4). Vendor providers and the factory arrive in later
cards and import their SDKs themselves.
"""

from agentic_ai_platform.llm.base import LLMProvider
from agentic_ai_platform.llm.errors import (
    LLMConfigError,
    LLMError,
    LLMTimeoutError,
    LLMVendorError,
    MissingAPIKeyError,
)
from agentic_ai_platform.llm.types import LLMResponse, Message, Role, TokenUsage

__all__ = [
    "LLMConfigError",
    "LLMError",
    "LLMProvider",
    "LLMResponse",
    "LLMTimeoutError",
    "LLMVendorError",
    "Message",
    "MissingAPIKeyError",
    "Role",
    "TokenUsage",
]
