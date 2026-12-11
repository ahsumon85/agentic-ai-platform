# syntax=docker/dockerfile:1
# Runs the FastAPI API. Build: docker build -t agentic-ai-platform .
FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

WORKDIR /app

# README.md is referenced by pyproject.toml (readme = "README.md").
COPY pyproject.toml README.md ./
COPY src ./src

RUN pip install .

# Run as a non-root user.
RUN useradd --create-home --uid 10001 appuser
USER appuser

EXPOSE 8000

# Host and port come from APP_HOST / APP_PORT (defaults match .env.example).
CMD ["sh", "-c", "exec uvicorn agentic_ai_platform.main:app --host \"${APP_HOST:-0.0.0.0}\" --port \"${APP_PORT:-8000}\""]
