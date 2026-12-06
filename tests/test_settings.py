import pytest
from pydantic import ValidationError

from agentic_ai_platform import __version__
from agentic_ai_platform.config import Settings, get_settings


@pytest.fixture(autouse=True)
def clean_env(monkeypatch, tmp_path):
    """Isolate each test from the real environment and any local .env file."""
    for name in ("APP_ENV", "LOG_LEVEL", "APP_HOST", "APP_PORT"):
        monkeypatch.delenv(name, raising=False)
    monkeypatch.chdir(tmp_path)


def test_package_has_version():
    assert __version__


def test_settings_load_from_env(monkeypatch):
    monkeypatch.setenv("APP_ENV", "test")
    monkeypatch.setenv("LOG_LEVEL", "DEBUG")
    monkeypatch.setenv("APP_HOST", "127.0.0.1")
    monkeypatch.setenv("APP_PORT", "9001")

    settings = get_settings()

    assert settings.app_env == "test"
    assert settings.log_level == "DEBUG"
    assert settings.app_host == "127.0.0.1"
    assert settings.app_port == 9001


def test_optional_settings_have_defaults(monkeypatch):
    monkeypatch.setenv("APP_ENV", "local")

    settings = get_settings()

    assert settings.log_level == "INFO"
    assert settings.app_host == "0.0.0.0"
    assert settings.app_port == 8000


def test_missing_required_setting_names_it():
    with pytest.raises(ValidationError) as exc_info:
        get_settings()

    assert "app_env" in str(exc_info.value).lower()


def test_settings_can_be_built_explicitly_without_env():
    settings = Settings(app_env="test")

    assert settings.app_env == "test"


def test_env_example_has_only_placeholders_and_loads(monkeypatch):
    """`.env.example` must load as-is and hold no real secret (C19)."""
    from pathlib import Path

    example = Path(__file__).resolve().parent.parent / ".env.example"
    settings = Settings(_env_file=example)

    assert settings.app_env == "local"
    keys = [
        line.split("=", 1)[0]
        for line in example.read_text().splitlines()
        if line and not line.startswith("#")
    ]
    assert keys == ["APP_ENV", "LOG_LEVEL", "APP_HOST", "APP_PORT"]
