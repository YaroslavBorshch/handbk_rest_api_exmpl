import uuid

from loguru import logger
from sqlalchemy import select, func, asc, desc
from sqlalchemy.ext.asyncio import AsyncSession

from src.modules.building.domain.aggregate.model import Building


class BuildingRepository:
    """репозиторий объектов"""

    def __init__(self, session: AsyncSession):
        self._session = session

    async def get_by_id(self, building_id: uuid.UUID) -> Building | None:
        result = await self._session.execute(
            select(Building).where(Building.id == building_id)
        )
        return result.scalar_one_or_none()

    async def get_all(self) -> list[Building]:
        result = await self._session.execute(select(Building))
        return list(result.scalars().all())

    async def save(self, building: Building) -> Building:
        self._session.add(building)
        await self._session.flush()
        return building

    async def delete(self, building: Building) -> None:
        await self._session.delete(building)
        await self._session.flush()

    async def get_list_with_pagination(
        self,
        limit: int = 100,
        offset: int = 0,
        order_by: str = "full_address",
        order_direction: str = "asc",
    ) -> tuple[list[Building], int]:
        """получить список объектов с пагинацией"""
        logger.debug(
            f"BuildingRepository: Executing paginated query with "
            f"limit={limit}, offset={offset}, order_by={order_by}, order_direction={order_direction}"
        )

        valid_order_fields = {"full_address", "created_at", "updated_at"}
        if order_by not in valid_order_fields:
            logger.debug(
                f"BuildingRepository: Invalid order_by field '{order_by}', using 'full_address'"
            )
            order_by = "full_address"

        query = select(Building)

        order_column = getattr(Building, order_by)
        if order_direction.lower() == "desc":
            query = query.order_by(desc(order_column))
        else:
            query = query.order_by(asc(order_column))

        query = query.limit(limit).offset(offset)
        result = await self._session.execute(query)
        buildings = list(result.scalars().all())

        count_query = select(func.count()).select_from(Building)
        count_result = await self._session.execute(count_query)
        total = count_result.scalar_one()

        logger.debug(
            f"BuildingRepository: Query executed successfully, "
            f"returned {len(buildings)} records out of {total} total"
        )

        return buildings, total
