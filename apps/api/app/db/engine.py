from sqlalchemy import create_engine
from sqlalchemy.engine import Engine

from app.core.config import Settings


def build_engine(settings: Settings) -> Engine:
    """
    Build a SQLAlchemy engine using the provided settings.

    Args:
        settings (Settings): The application settings containing the database URL.

    Returns:
        Engine: A SQLAlchemy engine instance.
    """
    if not settings.database_url:
        raise ValueError("Database URL is not set in the settings.")

    database_url = settings.database_url.get_secret_value()
    engine = create_engine(
        database_url, pool_pre_ping=True, pool_size=3, max_overflow=2, pool_timeout=10
    )

    return engine
