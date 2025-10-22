import uuid

from loguru import logger
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from src.modules.tag.infrastructure.hierarchy_queries import (
    TagHierarchyQueries,
)
from src.modules.organization.domain.aggregate.model import Organization
from src.modules.organization.infrastructure.filters import OrganizationFilters
from src.modules.organization.infrastructure.query_builder import (
    OrganizationQueryBuilder,
)
from sqlalchemy.orm import joinedload


class OrganizationRepository:
    """репозиторий организаций"""

    def __init__(self, session: AsyncSession, tag_queries: TagHierarchyQueries):
        self._session = session
        # подключаем вспомогатильный билдер
        self._query_builder = OrganizationQueryBuilder(tag_queries)

    async def get_by_id(
        self, organization_id: uuid.UUID
    ) -> Organization | None:
        logger.debug(
            f"OrganizationRepository: Fetching organization by id={organization_id}"
        )
        result = await self._session.execute(
            select(Organization).where(Organization.id == organization_id)
        )
        org = result.scalar_one_or_none()
        if org:
            logger.debug(
                f"OrganizationRepository: Found organization '{org.name}'"
            )
        else:
            logger.debug(f"OrganizationRepository: Organization not found")
        return org

    async def get_all(self) -> list[Organization]:
        result = await self._session.execute(select(Organization))
        return list(result.scalars().all())

    async def save(self, organization: Organization) -> Organization:
        self._session.add(organization)
        await self._session.flush()
        return organization

    async def delete(self, organization: Organization) -> None:
        await self._session.delete(organization)
        await self._session.flush()

    async def get_by_id_with_related(
        self, organization_id: uuid.UUID
    ) -> Organization | None:
        """получение по айди с подгруженными данными"""
        logger.debug(
            f"OrganizationRepository: Fetching organization with relations by id={organization_id}"
        )

        result = await self._session.execute(
            select(Organization)
            .where(Organization.id == organization_id)
            .options(
                joinedload(Organization.phones),
                joinedload(Organization.building),
                joinedload(Organization.tags),
            )
        )
        org = result.unique().scalar_one_or_none()

        if org:
            logger.debug(
                f"OrganizationRepository: Found organization '{org.name}' with "
                f"{len(org.phones)} phones, {len(org.tags)} tags"
            )
        else:
            logger.debug(f"OrganizationRepository: Organization not found")

        return org

    async def get_list_with_filters(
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
        """получение списка с фильтрацией"""
        logger.debug(
            f"OrganizationRepository: Executing filtered query with "
            f"building_id={building_id}, tag_id={tag_id}, name={name}, "
            f"limit={limit}, offset={offset}"
        )

        # валидируем параметры
        filters = OrganizationFilters(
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

        query = await self._query_builder.build_filtered_query(
            filters, with_relations=False
        )
        query = query.limit(filters.limit).offset(filters.offset)
        result = await self._session.execute(query)
        organizations = list(result.scalars().unique().all())

        count_query = await self._query_builder.build_count_query(filters)
        count_result = await self._session.execute(count_query)
        total = count_result.scalar_one()

        logger.debug(
            f"OrganizationRepository: Query executed successfully, "
            f"returned {len(organizations)} records out of {total} total"
        )

        return organizations, total
