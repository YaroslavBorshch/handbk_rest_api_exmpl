import functools
import logging
import time
from collections.abc import Sequence
from typing import Any, Callable, ParamSpec, Protocol, Self, TypeVar

from loguru import logger as loguru_logger
from sqlalchemy import inspect
from sqlalchemy.exc import InvalidRequestError, NoInspectionAvailable
from sqlalchemy.ext.asyncio import AsyncSession

logger = logging.getLogger(__name__)

P = ParamSpec("P")
R = TypeVar("R")


class UnitOfWorkProtocol(Protocol):
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    def __call__(self, *, reuse_session: bool = False) -> Self: ...


class UseCaseProtocol(Protocol):
    def __init__(self, uow: UnitOfWorkProtocol) -> None:
        self.uow = uow


def async_transactional(
    uc_for_reuse_session: list[str] | None = None, *, read_only: bool = False
) -> Callable[[Callable[P, R]], Callable[P, R]]:
    def decorator(func: Callable[P, R]) -> Callable[P, R]:
        @functools.wraps(func)
        async def wrapper(
            use_case: UseCaseProtocol, *args: P.args, **kwargs: P.kwargs
        ) -> R:
            start_time = time.time()
            func_name = f"{use_case.__class__.__name__}.{func.__name__}"

            loguru_logger.debug(
                f"Starting transaction for {func_name} (read_only={read_only})"
            )

            try:
                if not use_case.uow.session:
                    async with use_case.uow:
                        _set_session_in_use_cases(
                            use_case, uc_for_reuse_session
                        )
                        result = await func(use_case, *args, **kwargs)

                        if not read_only:
                            await _end_write_session(use_case, result)

                        execution_time = round(
                            (time.time() - start_time) * 1000, 2
                        )
                        loguru_logger.debug(
                            f"Transaction completed for {func_name} in {execution_time}ms"
                        )

                        # Warn about slow transactions
                        if execution_time > 1000:
                            loguru_logger.warning(
                                f"Slow transaction: {func_name} took {execution_time}ms"
                            )

                        return result

                else:
                    async with use_case.uow(reuse_session=True):
                        _set_session_in_use_cases(
                            use_case, uc_for_reuse_session
                        )
                        result = await func(use_case, *args, **kwargs)

                        execution_time = round(
                            (time.time() - start_time) * 1000, 2
                        )
                        loguru_logger.debug(
                            f"Nested transaction completed for {func_name} in {execution_time}ms"
                        )

                        return result

            except Exception as e:
                execution_time = round((time.time() - start_time) * 1000, 2)
                loguru_logger.error(
                    f"Transaction failed for {func_name} after {execution_time}ms: {type(e).__name__}",
                    exc_info=e,
                )
                raise

        return wrapper

    return decorator


def _set_session_in_use_cases(
    use_case: UseCaseProtocol, nested_use_cases: list[str] | None
) -> None:
    if not nested_use_cases:
        return

    for nested_uc_name in nested_use_cases:
        try:
            nested_use_case: UseCaseProtocol = getattr(use_case, nested_uc_name)
            nested_use_case.uow.session = use_case.uow.session
        except AttributeError as e:
            logger.error(
                f"Use case '{use_case.__class__.__name__}' missing attribute '{nested_uc_name}'"
            )
            raise AttributeError(
                f"Use case '{use_case.__class__.__name__}' has no attribute '{nested_uc_name}'. "
                f"Check uc_for_reuse_session parameter."
            ) from e


async def _end_write_session(use_case: UseCaseProtocol, result: Any) -> None:
    await use_case.uow.session.commit()

    if result is None:
        return

    if isinstance(result, Sequence) and not isinstance(result, (str, bytes)):
        for item in result:
            await _refresh_orm_object(use_case, item)
    else:
        await _refresh_orm_object(use_case, result)


async def _refresh_orm_object(use_case: UseCaseProtocol, obj: Any) -> None:
    if obj is None:
        return

    try:
        inspect(obj)

        if not use_case.uow.session.is_active:
            logger.warning(
                f"Session inactive, cannot refresh {obj.__class__.__name__}"
            )
            return

        await use_case.uow.session.refresh(obj)

    except NoInspectionAvailable:
        pass
    except InvalidRequestError as e:
        logger.warning(f"Cannot refresh {obj.__class__.__name__}: {e}")
    except Exception as e:
        logger.error(
            f"Unexpected error refreshing {obj.__class__.__name__}: {e}"
        )
