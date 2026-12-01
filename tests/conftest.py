import pytest
from fastapi.testclient import TestClient

from core.config import Settings, get_settings
from main import create_app


@pytest.fixture
def client() -> TestClient:
    """Fresh app per test - gives each test its own in-memory item store."""
    return TestClient(create_app())


@pytest.fixture
def auth_headers() -> dict[str, str]:
    """A bearer token accepted by the stub auth dependency (see core/auth.py).

    The stub accepts any non-empty token, so the value itself is arbitrary.
    """
    return {"Authorization": "Bearer test-token"}


@pytest.fixture(autouse=True)
def _isolate_settings(monkeypatch: pytest.MonkeyPatch) -> None:
    """Run every test against Settings defaults.

    mise exports overrides from .mise/config.local.toml into the shell, so
    without this a developer's local config would leak into the tests.
    """
    for name in Settings.model_fields:
        monkeypatch.delenv(name.upper(), raising=False)
    get_settings.cache_clear()
