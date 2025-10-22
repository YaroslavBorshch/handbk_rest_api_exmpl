import time
import uuid
from typing import Callable

from fastapi import Request, Response
from loguru import logger
from starlette.middleware.base import BaseHTTPMiddleware


class RequestLoggingMiddleware(BaseHTTPMiddleware):
    """лог хттп запросов"""

    async def dispatch(
        self, request: Request, call_next: Callable
    ) -> Response:
        request_id = str(uuid.uuid4())
        request.state.request_id = request_id
        method = request.method
        url = request.url.path
        query_params = dict(request.query_params)
        client_host = request.client.host if request.client else "unknown"

        logger.bind(request_id=request_id).info(
            f"→ {method} {url} | Client: {client_host} | Params: {query_params}"
        )

        start_time = time.time()

        try:
            response = await call_next(request)

            process_time = time.time() - start_time
            process_time_ms = round(process_time * 1000, 2)

            response.headers["X-Request-ID"] = request_id
            response.headers["X-Process-Time"] = str(process_time_ms)

            status_code = response.status_code
            log_level = "info"

            if status_code >= 500:
                log_level = "error"
            elif status_code >= 400:
                log_level = "warning"

            log_func = getattr(logger.bind(request_id=request_id), log_level)
            log_func(
                f"← {method} {url} | Status: {status_code} | Time: {process_time_ms}ms"
            )

            if process_time_ms > 1000:
                logger.bind(request_id=request_id).warning(
                    f"Slow request detected: {method} {url} took {process_time_ms}ms"
                )

            return response

        except Exception as exc:
            process_time = time.time() - start_time
            process_time_ms = round(process_time * 1000, 2)

            logger.bind(request_id=request_id).error(
                f"✗ {method} {url} | Error: {type(exc).__name__} | Time: {process_time_ms}ms",
                exc_info=exc,
            )

            raise


class PerformanceMonitoringMiddleware(BaseHTTPMiddleware):
    """мониторинг производительности"""

    def __init__(self, app, slow_request_threshold_ms: float = 1000.0):
        super().__init__(app)
        self.slow_request_threshold_ms = slow_request_threshold_ms
        self.request_count = 0
        self.error_count = 0
        self.total_time = 0.0

    async def dispatch(
        self, request: Request, call_next: Callable
    ) -> Response:
        start_time = time.time()

        try:
            response = await call_next(request)

            process_time = time.time() - start_time
            process_time_ms = process_time * 1000

            self.request_count += 1
            self.total_time += process_time

            if self.request_count % 100 == 0:
                avg_time_ms = round((self.total_time / self.request_count) * 1000, 2)
                logger.info(
                    f"Performance stats: {self.request_count} requests | "
                    f"Avg time: {avg_time_ms}ms | Errors: {self.error_count}"
                )

            return response

        except Exception as exc:
            self.error_count += 1
            raise
