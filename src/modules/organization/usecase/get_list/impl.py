import uuid

from loguru import logger
from src.db.transaction import async_transactional
from src.modules.organization.infrastructure.uow import OrganizationUnitOfWork
from src.modules.organization.domain.aggregate.model import Organization


class GetOrganizationsListUseCase:
    """получение списка организаций с фильтрацией"""

    def __init__(self, uow: OrganizationUnitOfWork) -> None:
        self.uow = uow

    @async_transactional(read_only=True)
    async def invoke(
        self,
        building_id: uuid.UUID | None = None,
        tag_id: uuid.UUID | None = None,
        tag_hierarchy: bool = False,
        name: str | None = None,
        latitude: float | None = None,
        longitude: float | None = None,
        radius: float | None = None,
        min_latitude: float | None = None,
        max_latitude: float | None = None,
        min_longitude: float | None = None,
        max_longitude: float | None = None,
        limit: int = 100,
        offset: int = 0,
        order_by: str = "name",
        order_direction: str = "asc",
    ) -> tuple[list[Organization], int]:

        logger.debug(
            f"GetOrganizationsListUseCase: Fetching organizations with filters - "
            f"building_id={building_id}, tag_id={tag_id}, tag_hierarchy={tag_hierarchy}, "
            f"name={name}, limit={limit}, offset={offset}"
        )

        organizations, total = await self.uow.repository.get_list_with_filters(
            building_id=building_id,
            tag_id=tag_id,
            tag_hierarchy=tag_hierarchy,
            name=name,
            latitude=latitude,
            longitude=longitude,
            radius=radius,
            min_latitude=min_latitude,
            max_latitude=max_latitude,
            min_longitude=min_longitude,
            max_longitude=max_longitude,
            limit=limit,
            offset=offset,
            order_by=order_by,
            order_direction=order_direction,
        )

        logger.info(
            f"GetOrganizationsListUseCase: Successfully retrieved {len(organizations)} "
            f"organizations out of {total} total"
        )

        return organizations, total
