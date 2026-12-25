from uuid import UUID

import pytest
from fastapi import HTTPException
from fastapi.testclient import TestClient
from sqlalchemy import select

from routewise.api.auth import Principal, TokenValidator
from routewise.config import Settings
from routewise.main import create_app
from routewise.persistence.database import Database
from routewise.persistence.models import Base, EvaluationQuestion


TENANT = UUID("11111111-1111-4111-8111-111111111111")
OWNER = UUID("22222222-2222-4222-8222-222222222222")
OTHER = UUID("33333333-3333-4333-8333-333333333333")

HEADERS = {"Authorization": "Bearer owner"}


@pytest.fixture
def client(tmp_path, monkeypatch):
    url = f"sqlite+pysqlite:///{(tmp_path / 'questions.db').as_posix()}"

    database = Database(url)
    try:
        Base.metadata.create_all(database.engine)
    finally:
        database.close()

    def validate(self, token):
        identities = {
            "owner": Principal(tenant_id=TENANT, object_id=OWNER),
            "other-user": Principal(tenant_id=TENANT, object_id=OTHER),
            "other-tenant": Principal(tenant_id=OTHER, object_id=OWNER),
        }

        if token not in identities:
            raise HTTPException(status_code=401)

        return identities[token]

    monkeypatch.setattr(TokenValidator, "validate", validate)

    settings = Settings(
        env="test",
        llm_provider="mock",
        database_url=url,
    )

    with TestClient(create_app(settings)) as test_client:
        yield test_client


def create(client, prompt="Original question"):
    response = client.post(
        "/questions",
        headers=HEADERS,
        json={"prompt": prompt},
    )
    assert response.status_code == 201
    return response.json()


def test_update_conflict_and_archive(client):
    original = create(client)

    body = {
        "prompt": "Updated question",
        "expected_version": original["version"],
    }

    updated = client.put(
        f"/questions/{original['id']}",
        headers=HEADERS,
        json=body,
    )

    assert updated.status_code == 200
    assert updated.json()["version"] == original["version"] + 1

    stale = client.put(
        f"/questions/{original['id']}",
        headers=HEADERS,
        json=body,
    )
    assert stale.status_code == 409

    stale_archive = client.delete(
        f"/questions/{original['id']}",
        headers=HEADERS,
        params={"expected_version": original["version"]},
    )
    assert stale_archive.status_code == 409

    archived = client.delete(
        f"/questions/{original['id']}",
        headers=HEADERS,
        params={"expected_version": updated.json()["version"]},
    )
    assert archived.status_code == 204

    page = client.get("/questions", headers=HEADERS).json()
    assert page["items"] == []
    assert page["total"] == 0

    with client.app.state.database.sessions() as session:
        row = session.scalar(
            select(EvaluationQuestion).where(
                EvaluationQuestion.id == original["id"]
            )
        )
        assert row is not None
        assert row.is_archived is True
        assert row.prompt == "Updated question"


@pytest.mark.parametrize("token", ["other-user", "other-tenant"])
def test_other_identity_cannot_read_edit_or_archive(client, token):
    question = create(client)
    headers = {"Authorization": f"Bearer {token}"}

    page = client.get("/questions", headers=headers).json()
    assert page["total"] == 0

    response = client.put(
        f"/questions/{question['id']}",
        headers=headers,
        json={
            "prompt": "Unauthorized replacement",
            "expected_version": question["version"],
        },
    )
    assert response.status_code == 404

    response = client.delete(
        f"/questions/{question['id']}",
        headers=headers,
        params={"expected_version": question["version"]},
    )
    assert response.status_code == 404

    owner_page = client.get("/questions", headers=HEADERS).json()
    assert owner_page["items"][0]["prompt"] == question["prompt"]


def test_search_and_pagination(client):
    created = [
        create(client, "Routing basics"),
        create(client, "Routing advanced"),
        create(client, "100% reliable"),
    ]

    first = client.get(
        "/questions",
        headers=HEADERS,
        params={"limit": 2, "offset": 0},
    ).json()

    second = client.get(
        "/questions",
        headers=HEADERS,
        params={"limit": 2, "offset": 2},
    ).json()

    assert first["total"] == second["total"] == 3
    assert len(first["items"]) == 2
    assert len(second["items"]) == 1

    found_ids = {
        item["id"] for item in first["items"] + second["items"]
    }
    assert found_ids == {item["id"] for item in created}

    search = client.get(
        "/questions",
        headers=HEADERS,
        params={"q": "ROUTING"},
    ).json()
    assert search["total"] == 2

    literal_percent = client.get(
        "/questions",
        headers=HEADERS,
        params={"q": "%"},
    ).json()
    assert literal_percent["total"] == 1


def test_mutations_require_authentication(client):
    question = create(client)

    assert client.put(
        f"/questions/{question['id']}",
        json={"prompt": "Change", "expected_version": 1},
    ).status_code == 401

    assert client.delete(
        f"/questions/{question['id']}",
        params={"expected_version": 1},
    ).status_code == 401