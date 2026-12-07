from collections.abc import Generator

from fastapi import HTTPException, Request, status
from sqlalchemy.orm import Session


def get_db(request: Request) -> Generator[Session, None, None]:
    """
    Dependency function to provide a database session for FastAPI endpoints.

    This function retrieves the session factory from the FastAPI application state and yields a database session.
    It ensures that the session is properly closed after use.

    Args:
        request (Request): The FastAPI request object.
    """
    session_factory = getattr(request.app.state, "session_factory", None)
    if session_factory is None:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Database session factory is not initialized.",
        )
    with session_factory() as session:
        yield session
