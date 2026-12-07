from sqlalchemy.engine import Engine
from sqlalchemy.orm import Session, sessionmaker


def build_session_factory(engine: Engine) -> sessionmaker[Session]:
    """
    Build a SQLAlchemy session using the provided engine.

    Args:
        engine (Engine): A SQLAlchemy engine instance.

    Returns:
        sessionmaker[Session]: A SQLAlchemy session factory.
    """
    session_factory = sessionmaker(
        bind=engine, autocommit=False, autoflush=False, expire_on_commit=False
    )
    return session_factory
