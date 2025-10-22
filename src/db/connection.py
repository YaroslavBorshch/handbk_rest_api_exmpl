from asyncio import current_task
from contextlib import asynccontextmanager
from typing import Callable

from loguru import logger
from sqlalchemy.ext.asyncio import (
    AsyncEngine,
    AsyncSession,
    async_scoped_session,
    create_async_engine,
)
from sqlalchemy.orm import sessionmaker


class AsyncDatabase:
    def __init__(self, db_uri: str) -> None:
        self._db_uri = db_uri
        self._engine: AsyncEngine | None = None
        self._session_factory = None

    async def connect(self, **kwargs):
        logger.info(f"Connecting to database...")
        try:
            self._engine = create_async_engine(self._db_uri, **kwargs)
            logger.info(f"Database connection established successfully")
            logger.debug(f"Database URI: {self._db_uri.split('@')[-1]}")
        except Exception as e:
            logger.error(f"Failed to connect to database: {e}", exc_info=e)
            raise

    async def disconnect(self):
        logger.info("Disconnecting from database...")
        try:
            await self._engine.dispose()
            logger.info("Database connection closed successfully")
        except Exception as e:
            logger.error(f"Error during database disconnect: {e}", exc_info=e)
            raise

    @property
    def engine(self):
        return self._engine

    def init_session_factory(self):
        logger.debug("Initializing database session factory")
        self._session_factory = async_scoped_session(
            sessionmaker(
                autocommit=False,
                autoflush=False,
                bind=self._engine,
                class_=AsyncSession,
            ),
            scopefunc=current_task,
        )
        logger.debug("Session factory initialized")

    @asynccontextmanager
    async def session(self) -> Callable[..., AsyncSession]:
        session: AsyncSession = self._session_factory()
        logger.debug(f"Opening database session: {id(session)}")
        try:
            yield session
        except Exception as e:
            logger.warning(f"Rolling back session {id(session)} due to error: {type(e).__name__}")
            await session.rollback()
            raise
        finally:
            logger.debug(f"Closing database session: {id(session)}")
            await session.close()
