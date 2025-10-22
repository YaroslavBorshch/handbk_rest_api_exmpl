import re

from fastapi import status, Request, FastAPI
from fastapi.exceptions import RequestValidationError, StarletteHTTPException
from loguru import logger
from sqlalchemy.exc import IntegrityError

from src.core.fastapi.responses import ErrorResponse, ORJSONResponse
from src.core.exceptions import (
    BadRequestError,
    NotFoundError,
    UnauthorizedError,
    ForbiddenError,
)


def init_error_handler(app: FastAPI, admin_email: str):
    @app.exception_handler(Exception)
    async def handle_internal_server_error(req: Request, exc: Exception):
        logger.error(
            f"Internal server error: {type(exc).__name__} - {str(exc)}",
            exc_info=exc,
        )
        content = ErrorResponse(
            title=type(exc).__name__,
            description=f"{str(exc)}. Contact admin at {admin_email}",
        )
        return ORJSONResponse(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            content=content.model_dump(),
        )

    @app.exception_handler(BadRequestError)
    async def handle_bad_request_error(req: Request, exc: BadRequestError):
        logger.warning(f"Bad request: {str(exc)}")
        content = ErrorResponse(
            title="invalid:data",
            description=str(exc),
        )
        return ORJSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content=content.model_dump(),
        )

    @app.exception_handler(NotFoundError)
    async def handle_not_found_error(req: Request, exc: NotFoundError):
        logger.info(f"Resource not found: {str(exc)}")
        content = ErrorResponse(
            title="not:found",
            description=str(exc),
        )
        return ORJSONResponse(
            status_code=status.HTTP_404_NOT_FOUND,
            content=content.model_dump(),
        )

    @app.exception_handler(RequestValidationError)
    async def handle_validation_error(
        req: Request, exc: RequestValidationError
    ):
        logger.warning(f"Validation error: {exc.errors()}")
        content = ErrorResponse(
            title="invalid:data",
            description="Validation failed",
            extra=exc.errors(),
        )
        return ORJSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content=content.model_dump(),
        )

    @app.exception_handler(StarletteHTTPException)
    async def handle_http_exception(req: Request, exc: StarletteHTTPException):
        if exc.status_code == status.HTTP_500_INTERNAL_SERVER_ERROR:
            return await handle_internal_server_error(req, exc)

        logger.info(f"HTTP {exc.status_code}: {exc.detail}")
        content = ErrorResponse(
            title=f"http:{exc.status_code}",
            description=str(exc.detail),
        )
        return ORJSONResponse(
            status_code=exc.status_code,
            content=content.model_dump(),
        )

    @app.exception_handler(IntegrityError)
    async def handle_integrity_error(req: Request, exc: IntegrityError):
        error_message = str(exc.orig) if exc.orig else str(exc)
        unique_regex = r"^DETAIL:  Key (.+)=(.+) already exists."
        unique_matches = re.findall(unique_regex, error_message, re.MULTILINE)

        if unique_matches:
            pattern = re.compile("[^A-Za-z0-9а-яА-Я,_.@-]")
            key = pattern.sub(" ", unique_matches[0][0]).strip()
            value = pattern.sub(" ", unique_matches[0][1]).strip()

            logger.warning(f"Unique constraint violation: {key}={value}")
            content = ErrorResponse(
                title="unique:constraint",
                description=f"Entity with {key} '{value}' already exists",
                extra={"key": key, "value": value},
            )
            return ORJSONResponse(
                status_code=status.HTTP_409_CONFLICT,
                content=content.model_dump(),
            )

        fk_regex = r"DETAIL:  Key .+ is not present in table"
        if re.search(fk_regex, error_message):
            logger.warning(f"Foreign key constraint violation: {error_message}")

            content = ErrorResponse(
                title="foreign_key:constraint",
                description="Referenced entity does not exist",
            )
            return ORJSONResponse(
                status_code=status.HTTP_400_BAD_REQUEST,
                content=content.model_dump(),
            )

        null_regex = (
            r"null value in column \"(.+)\" violates not-null constraint"
        )
        null_matches = re.findall(null_regex, error_message, re.IGNORECASE)

        if null_matches:
            column = null_matches[0]
            logger.warning(f"Not null constraint violation: {column}")
            content = ErrorResponse(
                title="not_null:constraint",
                description=f"Field '{column}' cannot be null",
                extra={"column": column},
            )
            return ORJSONResponse(
                status_code=status.HTTP_400_BAD_REQUEST,
                content=content.model_dump(),
            )

        logger.error(f"Database integrity error: {error_message}", exc_info=exc)
        content = ErrorResponse(
            title="database:integrity_error",
            description="Database constraint violation occurred",
        )
        return ORJSONResponse(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            content=content.model_dump(),
        )

    @app.exception_handler(UnauthorizedError)
    async def handle_unauthorized_error(req: Request, exc: UnauthorizedError):
        logger.warning(f"Unauthorized access: {str(exc)}")
        content = ErrorResponse(
            title="unauthorized",
            description=str(exc)
            or "Authentication credentials are missing or invalid",
        )
        return ORJSONResponse(
            status_code=status.HTTP_401_UNAUTHORIZED,
            content=content.model_dump(),
        )

    @app.exception_handler(ForbiddenError)
    async def handle_forbidden_error(req: Request, exc: ForbiddenError):
        logger.warning(f"Forbidden access: {str(exc)}")
        content = ErrorResponse(
            title="forbidden",
            description=str(exc)
            or "You don't have permission to access this resource",
        )
        return ORJSONResponse(
            status_code=status.HTTP_403_FORBIDDEN,
            content=content.model_dump(),
        )
