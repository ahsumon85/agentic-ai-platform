"""FastAPI application factory and ASGI entrypoint."""

from fastapi import FastAPI

from agentic_ai_platform import __version__
from agentic_ai_platform.config import Settings, get_settings


def create_app(settings: Settings | None = None) -> FastAPI:
    """Build the FastAPI app.

    Pass `settings` in tests. When omitted, settings are loaded from the
    environment, so a missing required value fails at startup (R4).
    """
    if settings is None:
        settings = get_settings()

    application = FastAPI(title="Agentic AI Platform", version=__version__)
    application.state.settings = settings

    @application.get("/health")
    def health() -> dict[str, str]:
        # Probe-friendly: version only, no database or network (R8).
        return {"status": "ok", "version": __version__}

    return application


def __getattr__(name: str) -> FastAPI:
    # `uvicorn agentic_ai_platform.main:app` resolves `app` on first access so
    # importing `create_app` in tests does not require APP_ENV.
    if name == "app":
        return create_app()
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
