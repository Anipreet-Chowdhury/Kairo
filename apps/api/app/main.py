from typing import Literal

from fastapi import FastAPI, status
from pydantic import BaseModel

app = FastAPI(title="Kairo API", version="0.0.1")


class HealthResponse(BaseModel):
    status: Literal["ok"]


# Health check endpoint
@app.get("/health", response_model=HealthResponse, status_code=status.HTTP_200_OK)
def health_check() -> HealthResponse:
    return HealthResponse(status="ok")
