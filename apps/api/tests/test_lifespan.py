from unittest.mock import MagicMock

import pytest
from fastapi.testclient import TestClient
from pydantic import SecretStr
from sqlalchemy.engine import Engine
from sqlalchemy.orm import sessionmaker

from app.main import app


def test_lifespan_without_database(client: TestClient) -> None:
    assert client.app.state.engine is None
    assert client.app.state.session_factory is None


def test_lifespan_with_database(monkeypatch: pytest.MonkeyPatch) -> None:
    mock_engine = MagicMock(spec=Engine)
    mock_factory = MagicMock(spec=sessionmaker)

    monkeypatch.setattr(
        app.state.settings,
        "database_url",
        SecretStr("postgresql://test"),
    )

    monkeypatch.setattr(
        "app.core.lifespan.build_engine",
        lambda settings: mock_engine,
    )

    monkeypatch.setattr(
        "app.core.lifespan.build_session_factory", lambda settings: mock_factory
    )

    with TestClient(app):
        assert app.state.engine is mock_engine
        assert app.state.session_factory is mock_factory
        mock_engine.dispose.assert_not_called()

    mock_engine.dispose.assert_called_once()


def test_lifespan_startup_failure(monkeypatch: pytest.MonkeyPatch) -> None:
    mock_engine = MagicMock(spec=Engine)

    monkeypatch.setattr(
        app.state.settings,
        "database_url",
        SecretStr("postgresql://test"),
    )

    monkeypatch.setattr(
        "app.core.lifespan.build_engine",
        lambda settings: mock_engine,
    )

    mock_factory_builder = MagicMock(
        side_effect=RuntimeError("Session factory initialization failed")
    )

    monkeypatch.setattr(
        "app.core.lifespan.build_session_factory",
        mock_factory_builder,
    )

    with (
        pytest.raises(RuntimeError, match="Session factory initialization failed"),
        TestClient(app),
    ):
        pass

    mock_engine.dispose.assert_called_once()
