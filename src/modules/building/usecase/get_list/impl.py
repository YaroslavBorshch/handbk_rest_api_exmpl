from loguru import logger
from src.db.transaction import async_transactional
from src.modules.building.infrastructure.uow import BuildingUnitOfWork
from src.modules.building.domain.aggregate.model import Building


class GetBuildingsListUseCase:
    """получить список объектов"""

    def __init__(self, uow: BuildingUnitOfWork) -> None:
        self.uow = uow

    @async_transactional(read_only=True)
    async def invoke(
        self,
        limit: int = 100,
        offset: int = 0,
        order_by: str = "full_address",
        order_direction: str = "asc",
    ) -> tuple[list[Building], int]:
        logger.debug(
            f"GetBuildingsListUseCase: Fetching buildings with "
            f"limit={limit}, offset={offset}, order_by={order_by}"
        )

        buildings, total = await self.uow.repository.get_list_with_pagination(
            limit=limit,
            offset=offset,
            order_by=order_by,
            order_direction=order_direction,
        )

        logger.info(
            f"GetBuildingsListUseCase: Successfully retrieved {len(buildings)} "
            f"buildings out of {total} total"
        )

        return buildings, total
