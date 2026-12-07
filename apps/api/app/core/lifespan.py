from collections.abc import AsyncGenerator
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.db.engine import build_engine
from app.db.session import build_session_factory


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None, None]:
    """
    Lifespan context manager for FastAPI application.

    This function is called when the application starts and stops. It initializes the database engine
    and session factory, and ensures proper cleanup on shutdown.

    Args:
        app (FastAPI): The FastAPI application instance.
    """
    engine = None
    session_factory = None
    try:
        if app.state.settings.database_url:
            engine = build_engine(app.state.settings)
            session_factory = build_session_factory(engine)

        # Store the engine and session factory in the app state for later use
        app.state.engine = engine
        app.state.session_factory = session_factory

        yield  # Control is returned to the FastAPI application
    finally:
        # Cleanup resources on application shutdown
        if engine is not None:
            engine.dispose()
