from typing import Literal

from fastapi import FastAPI, status
from pydantic import BaseModel

from app.core.config import Settings

settings = Settings()
app = FastAPI(
    title=settings.app_name, version=settings.app_version, debug=settings.debug
)


class HealthResponse(BaseModel):
    status: Literal["ok"]


# Health check endpoint
@app.get("/health", response_model=HealthResponse, status_code=status.HTTP_200_OK)
def health_check() -> HealthResponse:
    return HealthResponse(status="ok")
