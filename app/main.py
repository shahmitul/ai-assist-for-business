from fastapi import FastAPI
from app.api.v1.api import api_router
from app.core.config import settings

def create_app() -> FastAPI:
    """Application Factory to initialize the FastAPI app."""
    app = FastAPI(
        title=settings.PROJECT_NAME,
        openapi_url="/api/v1/openapi.json"
    )

    # Add Routers
    app.include_router(api_router, prefix="/api/v1")


    return app

app = create_app()