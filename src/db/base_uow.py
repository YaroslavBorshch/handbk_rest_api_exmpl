from typing import Optional, Type

from loguru import logger
from sqlalchemy.ext.asyncio import AsyncEngine, AsyncSession


class AsyncBaseUnitOfWork:
    def __init__(self, engine: AsyncEngine) -> None:
        self.engine = engine
        self.session: Optional[AsyncSession] = None
        self.reuse_session: bool = False

    def __call__(self, *, reuse_session: bool = False):
        self.reuse_session = reuse_session
        return self

    async def __aenter__(self):
        if not self.session or not self.reuse_session:
            self.session = AsyncSession(self.engine, autoflush=False)
            logger.debug(f"UoW: Created new session {id(self.session)}")
        else:
            logger.debug(f"UoW: Reusing existing session {id(self.session)}")

    async def __aexit__(
        self,
        exc_type: Optional[Type[Exception]],
        exc_val: Optional[Exception],
        traceback,
    ):
        if not self.reuse_session:
            if exc_type:
                logger.debug(
                    f"UoW: Rolling back session {id(self.session)} due to exception: {exc_type.__name__}"
                )
                await self.rollback()

            logger.debug(f"UoW: Closing session {id(self.session)}")
            await self.session.close()

    async def commit(self):
        logger.debug(f"UoW: Committing session {id(self.session)}")
        await self.session.commit()

    async def flush(self):
        logger.debug(f"UoW: Flushing session {id(self.session)}")
        await self.session.flush()

    async def refresh(self, item):
        logger.debug(
            f"UoW: Refreshing item {type(item).__name__} in session {id(self.session)}"
        )
        await self.session.refresh(item)

    async def rollback(self):
        logger.debug(f"UoW: Rolling back session {id(self.session)}")
        await self.session.rollback()
