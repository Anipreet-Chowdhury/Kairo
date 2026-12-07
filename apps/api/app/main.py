
from fastapi import FastAPI

from app.core.config import Settings
from app.core.lifespan import lifespan
from app.routes.health import router as health_router

settings = Settings()
app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    debug=settings.debug,
    lifespan=lifespan,
)
app.state.settings = settings  # Store settings in the app state for global access


app.include_router(health_router) # Include the health check router





