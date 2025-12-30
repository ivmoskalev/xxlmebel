from collections.abc import AsyncGenerator
from contextlib import asynccontextmanager

import uvicorn
from fastapi import FastAPI

from app.logging_config import get_logger, setup_logging
from app.middleware import RequestLoggingMiddleware
from app.routers import furniture, orders

# Setup logging
setup_logging()
logger = get_logger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None, None]:
    """Handle application startup and shutdown events."""
    # Startup
    logger.info("Furniture Store API starting up")
    yield
    # Shutdown
    logger.info("Furniture Store API shutting down")


app = FastAPI(
    title="Furniture Store API",
    description="REST API for furniture store",
    version="0.1.0",
    lifespan=lifespan,
)

# Add request logging middleware
app.add_middleware(RequestLoggingMiddleware)

# Include routers
app.include_router(furniture.router)
app.include_router(orders.router)


@app.get("/health")
def health_check() -> dict[str, str]:
    """Health check endpoint."""
    logger.debug("Health check requested")
    return {"status": "ok"}


def run() -> None:
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)


if __name__ == "__main__":
    run()
