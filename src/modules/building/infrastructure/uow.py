from sqlalchemy.ext.asyncio import AsyncEngine

from src.db.base_uow import AsyncBaseUnitOfWork
from src.modules.building.infrastructure.impl import BuildingRepository


class BuildingUnitOfWork(AsyncBaseUnitOfWork):

    def __init__(self, engine: AsyncEngine) -> None:
        super().__init__(engine)
        self.repository: BuildingRepository | None = None

    async def __aenter__(self):
        await super().__aenter__()
        self.repository: BuildingRepository = BuildingRepository(self.session)
