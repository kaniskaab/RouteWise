from time import time
from types import SimpleNamespace

import jwt
import pytest
from cryptography.hazmat.primitives.asymmetric import rsa
from fastapi.testclient import TestClient
from jwt import PyJWKClient

from routewise.config import Settings
from routewise.main import create_app

TENANT_ID = "11111111-1111-4111-8111-111111111111"
API_ID = "22222222-2222-4222-8222-222222222222"
SPA_ID = "33333333-3333-4333-8333-333333333333"
USER_ID = "44444444-4444-4444-8444-444444444444"

BODY = {
    "model": "test-model",
    "messages": [
        {"role": "user", "content": "Explain model routing"},
    ],
}

@pytest.fixture(scope="module")
def signing_key():
    return rsa.generate_private_key(
        public_exponent=65537,
        key_size=2048,
    )

@pytest.fixture
def client(monkeypatch, signing_key):
    def resolve_key(self, token):
        return SimpleNamespace(key=signing_key.public_key())

    monkeypatch.setattr(
        PyJWKClient,
        "get_signing_key_from_jwt",
        resolve_key,
    )

    settings = Settings(
        env="test",
        llm_provider="mock",
        entra_tenant_id=TENANT_ID,
        entra_api_client_id=API_ID,
        entra_spa_client_id=SPA_ID,
    )

    with TestClient(create_app(settings)) as test_client:
        yield test_client

def make_token(signing_key, **overrides):
    now = int(time())

    claims = {
        "iss": (
            "https://login.microsoftonline.com/"
            f"{TENANT_ID}/v2.0"
        ),
        "aud": API_ID,
        "tid": TENANT_ID,
        "oid": USER_ID,
        "azp": SPA_ID,
        "ver": "2.0",
        "scp": "access_as_user",
        "iat": now - 10,
        "nbf": now - 10,
        "exp": now + 300,
    }
    claims.update(overrides)

    return jwt.encode(
        claims,
        signing_key,
        algorithm="RS256",
        headers={"kid": "test_key"},
    )

def test_health_remains_public(client):
    assert client.get("/health").status_code == 200

def test_completion_requires_token(client):
    response = client.post("/completions", json=BODY)

    assert response.status_code == 401
    assert response.headers["www-authenticate"] == "Bearer"
def test_valid_token_returns_mock(client, signing_key):
    token = make_token(signing_key)

    response = client.post(
        "/completions",
        json=BODY,
        headers={"Authorization": f"Bearer {token}"},
    )

    assert response.status_code == 200
    assert response.json()["provider"] == "mock"
    assert response.json()["text"] == (
        "Mock response: the provider interface works."
    )


@pytest.mark.parametrize(
    ("overrides", "expected_status"),
    [
        ({"aud": SPA_ID}, 401),
        ({"iss": "https://invalid.example/v2.0"}, 401),
        ({"tid": USER_ID}, 401),
        ({"ver": "1.0"}, 401),
        ({"exp": 1}, 401),
        ({"scp": "another_permission"}, 403),
        ({"azp": API_ID}, 403),
    ],
)
def test_rejected_claims(
    client,
    signing_key,
    overrides,
    expected_status,
):
    token = make_token(signing_key, **overrides)

    response = client.post(
        "/completions",
        json=BODY,
        headers={"Authorization": f"Bearer {token}"},
    )

    assert response.status_code == expected_status


def test_invalid_signature_is_rejected(client):
    different_key = rsa.generate_private_key(
        public_exponent=65537,
        key_size=2048,
    )
    token = make_token(different_key)

    response = client.post(
        "/completions",
        json=BODY,
        headers={"Authorization": f"Bearer {token}"},
    )

    assert response.status_code == 401


def test_missing_auth_configuration_fails_closed():
    settings = Settings(
        env="test",
        llm_provider="mock",
        entra_tenant_id=None,
        entra_api_client_id=None,
        entra_spa_client_id=None,
    )

    with TestClient(create_app(settings)) as client:
        response = client.post(
            "/completions",
            json=BODY,
            headers={"Authorization": "Bearer placeholder"},
        )

    assert response.status_code == 503

def test_vault_probe_requires_token(client, monkeypatch):
    from routewise.services import key_vault

    async def unexpected_read(settings):
        raise AssertionError("Unauthenticated request reached Key Vault")

    monkeypatch.setattr(
        key_vault,
        "check_key_vault",
        unexpected_read,
    )

    response = client.post("/diagnostics/key-vault")

    assert response.status_code == 401


@pytest.mark.parametrize(
    ("vault_status", "expected_http"),
    [
        ("ok", 200),
        ("access_denied", 503),
        ("secret_missing", 503),
        ("unavailable", 503),
        ("not_configured", 503),
    ],
)
def test_vault_probe_response(
    client,
    signing_key,
    monkeypatch,
    vault_status,
    expected_http,
):
    from routewise.services import key_vault

    async def fake_check(settings):
        return vault_status

    monkeypatch.setattr(
        key_vault,
        "check_key_vault",
        fake_check,
    )

    token = make_token(signing_key)

    response = client.post(
        "/diagnostics/key-vault",
        headers={"Authorization": f"Bearer {token}"},
    )

    assert response.status_code == expected_http
    assert response.json() == {"status": vault_status}
    assert response.headers["cache-control"] == "no-store"

def test_questions_require_authentication(client):
    assert client.get("/questions").status_code == 401

    response = client.post(
        "/questions",
        json={"prompt": "Explain model routing"},
    )

    assert response.status_code == 401