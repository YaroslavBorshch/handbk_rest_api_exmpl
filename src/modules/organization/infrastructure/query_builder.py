import uuid
from typing import Any

from geoalchemy2.functions import (
    ST_DWithin,
    ST_MakeEnvelope,
    ST_Intersects,
    ST_SetSRID,
    ST_MakePoint,
)
from geoalchemy2.types import Geography
from sqlalchemy import Select, and_, desc, func, or_, select
from sqlalchemy.orm import joinedload

from src.modules.tag.infrastructure.hierarchy_queries import (
    TagHierarchyQueries,
)
from src.modules.organization.domain.aggregate.model import Organization
from src.modules.organization.infrastructure.filters import OrganizationFilters
from src.persistance.building.entity import BuildingEntity
from src.persistance.organization.entity import organization_tags


class OrganizationQueryBuilder:
    """формирование запросов организаций"""

    def __init__(self, tag_queries: TagHierarchyQueries):
        # подключаем вспомогательный запрос под фильтр для дерева деятельностей
        self._tag_queries = tag_queries

    async def build_filtered_query(
        self,
        filters: OrganizationFilters,
        with_relations: bool = False,
        with_ordering: bool = True,
    ) -> Select:
        # формируем базовый запрос
        query = select(Organization)

        # подгружаем связи (игнорим для подсчета)
        if with_relations:
            query = self._apply_relationship_loading(query)

        # фильтр по объектам
        query = await self._apply_building_filter(query, filters)
        # фильтр по деятельностям
        query = await self._apply_tag_filter(query, filters)
        # поиск по имени
        query = self._apply_name_filter(query, filters)
        # фильтр по гео
        query = await self._apply_geo_filters(query, filters)

        # сортировка
        if with_ordering:
            query = self._apply_ordering(query, filters)

        return query

    def _apply_relationship_loading(self, query: Select) -> Select:
        """подгружаем связи"""

        return query.options(
            joinedload(Organization.phones),
            joinedload(Organization.building),
            joinedload(Organization.tags),
        )

    async def _apply_building_filter(
        self, query: Select, filters: OrganizationFilters
    ) -> Select:
        """фильтрация по объекту"""

        if filters.building_id is None:
            return query
        # TODO:: можно сделать как фильтр по списку объектов
        return query.where(Organization.building_id == filters.building_id)

    async def _apply_tag_filter(
        self, query: Select, filters: OrganizationFilters
    ) -> Select:
        """фильтрация по деятельностям"""

        if filters.tag_id is None:
            return query

        # если выполняем поиск с вложенностью, то получаем список потомков
        if filters.tag_hierarchy:
            tag_ids = await self._tag_queries.get_all_descendants_ids(
                filters.tag_id
            )
        else:
            # иначе просто по айдишнику
            tag_ids = [filters.tag_id]

        query = query.join(
            organization_tags,
            Organization.id == organization_tags.c.organization_id,
        ).where(organization_tags.c.tag_id.in_(tag_ids))

        query = query.distinct()
        return query

    def _apply_name_filter(
        self, query: Select, filters: OrganizationFilters
    ) -> Select:
        """поиск по имени"""

        if filters.name is None:
            return query

        search_pattern = f"%{filters.name}%"
        return query.where(Organization.name.ilike(search_pattern))

    async def _apply_geo_filters(
        self, query: Select, filters: OrganizationFilters
    ) -> Select:
        """фильтрация по гео"""

        if not filters.has_geo_search():
            return query

        query = query.join(
            BuildingEntity, Organization.building_id == BuildingEntity.id
        )

        if filters.has_radius_search():
            query = self._apply_radius_filter(query, filters)
        elif filters.has_bbox_search():
            query = self._apply_bbox_filter(query, filters)

        return query

    def _apply_radius_filter(
        self, query: Select, filters: OrganizationFilters
    ) -> Select:
        """фильтрация по радиусу"""

        # создаем точку по указанным координатам
        center_point = ST_SetSRID(
            ST_MakePoint(filters.longitude, filters.latitude),
            4326,  # WGS 84 coordinate system
        )

        # фильтруем по радиусу
        return query.where(
            func.ST_DWithin(
                func.cast(BuildingEntity.location, Geography),
                func.cast(center_point, Geography),
                filters.radius,
            )
        )

    def _apply_bbox_filter(
        self, query: Select, filters: OrganizationFilters
    ) -> Select:
        """фильтрация по прямоугольнику"""

        # создаем прямоугольник по указанным координатам
        bbox = ST_MakeEnvelope(
            filters.min_longitude,
            filters.min_latitude,
            filters.max_longitude,
            filters.max_latitude,
            4326,
        )

        # фильтруем по прямоугольнику
        return query.where(ST_Intersects(BuildingEntity.location, bbox))

    def _apply_ordering(
        self, query: Select, filters: OrganizationFilters
    ) -> Select:
        """Применяем сортировку"""

        # TODO:: убрать хардкод сортировки
        order_columns = {
            "name": Organization.name,
            "created_at": Organization.created_at,
            "updated_at": Organization.updated_at,
        }

        order_column = order_columns.get(filters.order_by, Organization.name)

        if filters.order_direction == "desc":
            order_column = desc(order_column)

        return query.order_by(order_column)

    async def build_count_query(self, filters: OrganizationFilters) -> Select:
        """запрос на подсчет"""

        # формируем базовый запрос без подгрузки связей и сортировки
        base_query = await self.build_filtered_query(
            filters, with_relations=False, with_ordering=False
        )

        base_query = base_query.with_only_columns(Organization.id)

        subquery = base_query.subquery()
        count_query = select(func.count()).select_from(subquery)

        return count_query
