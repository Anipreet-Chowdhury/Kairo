from unittest.mock import MagicMock

from fastapi import Request
from sqlalchemy.orm import Session

from app.db.dependencies import get_db


def test_database_session_cleanup() -> None:
    mock_session = MagicMock(spec=Session)

    mock_factory = MagicMock()
    mock_factory.return_value.__enter__.return_value = mock_session

    mock_request = MagicMock(spec=Request)
    mock_request.app.state.session_factory = mock_factory

    dependency = get_db(mock_request)

    assert next(dependency) is mock_session

    dependency.close()

    mock_factory.assert_called_once()
    mock_factory.return_value.__exit__.assert_called_once()
