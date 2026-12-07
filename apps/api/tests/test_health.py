from unittest.mock import MagicMock

import pytest
from fastapi.testclient import TestClient
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from app.db.dependencies import get_db


def test_health_check(client: TestClient):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_undefined_route(client: TestClient):
    response = client.get("/undefined-route")
    assert response.status_code == 404
    assert response.json() == {"detail": "Not Found"}


def test_database_health_without_database(client: TestClient) -> None:
    response = client.get("/health/db")
    assert response.status_code == 503
    assert response.json() == {"detail": "Database session factory is not initialized."}

def test_database_health_success(client: TestClient, monkeypatch: pytest.MonkeyPatch) -> None:
    mock_session = MagicMock(spec=Session)

    monkeypatch.setitem(
        client.app.dependency_overrides,
        get_db,
        lambda: mock_session
    )

    response = client.get("/health/db")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}

def test_database_health_failure(client: TestClient, monkeypatch: pytest.MonkeyPatch) -> None:
    mock_session = MagicMock(spec=Session)
    mock_session.execute.side_effect = SQLAlchemyError("Simulated failure")

    monkeypatch.setitem(
        client.app.dependency_overrides,
        get_db,
        lambda: mock_session
    )

    response = client.get("/health/db")
    assert response.status_code == 503
    assert response.json() == {"detail": "Database connection is unavailable"}
    mock_session.execute.assert_called_once()