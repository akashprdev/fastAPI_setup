from contextlib import asynccontextmanager

from fastapi import FastAPI
from sqlalchemy import text
import structlog

from app.core.config import settings
from app.core.logging import setup_logging
from app.db.session import engine
from app.router.v1.router import router

setup_logging()
logger = structlog.get_logger()


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Test database connection on startup
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))
        logger.info("database_connection_successful")

        # Create database tables if they do not exist
        from app.db.base import Base
        from app.models.user import User  # noqa

        Base.metadata.create_all(bind=engine)
        logger.info("database_tables_created_successfully")
    except Exception as e:
        logger.error(f"database_connection/initialization_failed: {e}")
    yield


def create_app() -> FastAPI:
    app = FastAPI(
        title=settings.APP_NAME,
        version=settings.APP_VERSION,
        debug=settings.DEBUG,
        lifespan=lifespan,
    )

    app.include_router(
        router,
        prefix="/api/v1",
    )

    return app


app = create_app()
