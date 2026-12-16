import pytest
from fastapi.testclient import TestClient
from pydantic import ValidationError

from routewise.config import Settings
from routewise.main import create_app

def test_health_returs_ok() -> None:
    app = create_app(Settings(env="test"))

    with TestClient(app) as client:
        response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {
        "status": "ok",
        "environment":"test",
    }

def test_invalid_environment_is_rejected(monkeypatch) -> None:
    monkeypatch.setenv("ROUTEWISE_ENV", "invalid")

    with pytest.raises(ValidationError):
        Settings()

def test_browser_origin_is_allowed() -> None:
    app = create_app(
        Settings(env="test", web_origin="http://localhost:5173")
    )

    with TestClient(app) as client:
        response = client.get(
            "/health",
            headers={"Origin": "http://localhost:5173"},
        )

    assert response.headers["access-control-allow-origin"] == (
        "http://localhost:5173"
    )