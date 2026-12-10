from fastapi.testclient import TestClient

from agentic_ai_platform import __version__
from agentic_ai_platform.config import Settings
from agentic_ai_platform.main import create_app


def test_health_returns_ok_and_version():
    app = create_app(Settings(app_env="test"))
    client = TestClient(app)

    response = client.get("/health")

    assert response.status_code == 200
    assert response.headers["content-type"].startswith("application/json")
    assert response.json() == {"status": "ok", "version": __version__}


def test_create_app_does_not_read_env_when_settings_are_passed(monkeypatch):
    """Startup validation stays in the entrypoint; tests pass Settings explicitly."""
    for name in ("APP_ENV", "LOG_LEVEL", "APP_HOST", "APP_PORT"):
        monkeypatch.delenv(name, raising=False)

    response = TestClient(create_app(Settings(app_env="test"))).get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "ok"
