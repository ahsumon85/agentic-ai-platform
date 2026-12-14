"""Error types for the LLM provider layer (spec 003 R5).

Callers catch these errors and never a vendor SDK exception. The hierarchy is:

    LLMError
    ├── LLMConfigError
    │   └── MissingAPIKeyError
    ├── LLMTimeoutError
    └── LLMVendorError

Error messages must never contain an API key value (constitution C20).
`MissingAPIKeyError` names the missing environment variable instead.
"""


class LLMError(Exception):
    """Base class for every error raised by the LLM provider layer."""


class LLMConfigError(LLMError):
    """The provider configuration is invalid, for example an unknown provider name."""


class MissingAPIKeyError(LLMConfigError):
    """The chosen real provider has no API key.

    The message names the missing environment variable (for example
    `OPENAI_API_KEY`) and never includes a key value.
    """


class LLMTimeoutError(LLMError):
    """A vendor call took longer than the configured timeout."""


class LLMVendorError(LLMError):
    """The vendor returned an error or an unusable response.

    Examples: authentication failure, rate limit, server error, or a response
    that cannot be read.
    """
