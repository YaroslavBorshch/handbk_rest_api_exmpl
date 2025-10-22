import asyncio
from contextlib import asynccontextmanager

from dependency_injector.containers import DynamicContainer
from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import ORJSONResponse
from sqlalchemy.orm import clear_mappers
from src.core.config import ApplicationSettings
from src.core.fastapi.error import init_error_handler
from src.core.fastapi.mapper import start_mapper
from src.core.fastapi.middleware import (
    RequestLoggingMiddleware,
    PerformanceMonitoringMiddleware,
)
from src.core.fastapi.routes import add_routes
from src.dependency.container import Container
from src.log_config.costum_logging import make_logger


def create_app(*args, **kwargs) -> FastAPI:
    settings = ApplicationSettings()

    logger = make_logger(
        log_level=settings.log.level,
        log_file=f"logs/{settings.app_type.value.replace('/', '-')}.log",
    )

    container = Container()
    container.settings = settings
    db = container.db()

    @asynccontextmanager
    async def lifespan(app: FastAPI):
        logger.info("Starting application")

        await db.connect(pool_size=15)
        start_mapper()

        base_url = f"/{settings.project_name}/{settings.app_type.value}"
        logger.info(f"API docs: {base_url}/docs")
        logger.info(
            f"Application: {settings.project_name} v{settings.app_version}"
        )

        yield

        logger.info("Stopping application")
        clear_mappers()
        await db.disconnect()

    application = FastAPI(
        title=f"{settings.project_name.title()} API",
        version=settings.app_version,
        description="REST API and backend services",
        docs_url=f"/{settings.project_name}/{settings.app_type.value}/docs",
        redoc_url=f"/{settings.project_name}/{settings.app_type.value}/redoc",
        openapi_url=f"/{settings.project_name}/{settings.app_type.value}/openapi.json",
        default_response_class=ORJSONResponse,
        contact=dict(
            name="Администратор",
            email="emeil@email.com",
        ),
        servers=[],
        lifespan=lifespan,
    )
    application.container = container

    add_routes(application)

    application.add_middleware(RequestLoggingMiddleware)
    application.add_middleware(
        PerformanceMonitoringMiddleware, slow_request_threshold_ms=1000.0
    )
    application.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    init_error_handler(application, "emeil@email.com")

    return application
