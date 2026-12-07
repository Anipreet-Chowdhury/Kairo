from typing import Annotated, Literal

from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from app.db.dependencies import get_db

router = APIRouter(
    tags=["Health"], prefix="/health"
)  # Prefix for all health check endpoints


class HealthResponse(BaseModel):
    status: Literal["ok"]


@router.get("", response_model=HealthResponse, status_code=status.HTTP_200_OK)
async def health_check() -> HealthResponse:
    """
    Health check endpoint to verify the application's health status.

    Returns:
        HealthResponse: A response indicating the health status of the application.
    """
    return HealthResponse(status="ok")


@router.get("/db", response_model=HealthResponse, status_code=status.HTTP_200_OK)
def health_check_db(db: Annotated[Session, Depends(get_db)]) -> HealthResponse:
    """
    Health check endpoint to verify the database connection.

    Args:
        db (Session): The database session provided by the get_db dependency.

    Returns:
        HealthResponse: A response indicating the health status of the database connection.

    Raises:
        HTTPException: If the database connection is not healthy.
    """
    try:
        # Execute a simple query to check the database connection
        db.execute(text("SELECT 1"))
        return HealthResponse(status="ok")
    except SQLAlchemyError as e:
        # If there's an error, raise an HTTPException with a 503 status code
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Database connection is unavailable",
        ) from e
