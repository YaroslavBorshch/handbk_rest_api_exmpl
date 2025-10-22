import uuid

from sqlalchemy import select, union_all
from sqlalchemy.orm import aliased
from sqlalchemy.ext.asyncio import AsyncSession

from src.modules.tag.domain.aggregate.model import Tag
from src.persistance.tag.entity import TagEntity


class TagHierarchyQueries:
    """вспомогательные запросы для работы с деревом деятельностей"""

    def __init__(self, session: AsyncSession):
        self._session = session

    async def get_all_descendants_ids(
        self, tag_id: uuid.UUID
    ) -> list[uuid.UUID]:
        """получить всех потомков деятельности"""

        base_query = (
            select(
                TagEntity.id,
                TagEntity.parent_id,
                TagEntity.level,
            )
            .where(TagEntity.id == tag_id)
            .cte(name="hierarchy", recursive=True)
        )

        base_alias = aliased(base_query, name="h")
        recursive_query = (
            select(
                TagEntity.id,
                TagEntity.parent_id,
                TagEntity.level,
            )
            .select_from(TagEntity)
            .join(base_alias, TagEntity.parent_id == base_alias.c.id)
            .where(TagEntity.level <= 3)
        )

        cte = base_query.union_all(recursive_query)

        final_query = select(cte.c.id)
        result = await self._session.execute(final_query)
        return [row[0] for row in result.fetchall()]

    async def get_all_ancestors_ids(
        self, tag_id: uuid.UUID
    ) -> list[uuid.UUID]:
        """получить всех предков деятельности"""

        ancestors = []
        current_id = tag_id
        # TODO:: убрать хардкод на уровень вложенности
        for _ in range(2):
            result = await self._session.execute(
                select(TagEntity.parent_id).where(
                    TagEntity.id == current_id
                )
            )
            parent_id = result.scalar_one_or_none()

            if parent_id is None:
                break

            ancestors.append(parent_id)
            current_id = parent_id

        return ancestors

    async def get_children(self, tag_id: uuid.UUID) -> list[Tag]:
        """получить единственного потомка"""

        result = await self._session.execute(
            select(Tag)
            .where(Tag.parent_id == tag_id)
            .order_by(Tag.name)
        )
        return list(result.scalars().all())

    async def get_tree(
        self, root_id: uuid.UUID | None = None
    ) -> list[Tag]:
        """получить все древо"""

        if root_id is None:
            result = await self._session.execute(
                select(Tag)
                .where(Tag.level == 1)
                .order_by(Tag.name)
            )
        else:
            descendant_ids = await self.get_all_descendants_ids(root_id)
            result = await self._session.execute(
                select(Tag)
                .where(Tag.id.in_(descendant_ids))
                .order_by(Tag.level, Tag.name)
            )

        return list(result.scalars().all())

    async def validate_hierarchy(
        self, parent_id: uuid.UUID | None, proposed_level: int
    ) -> bool:
        """проверка уровня вложенности"""
        # TODO:: убрать хардкод уровня вложенности
        if proposed_level < 1 or proposed_level > 3:
            return False

        result = await self._session.execute(
            select(TagEntity.level).where(TagEntity.id == parent_id)
        )
        parent_level = result.scalar_one_or_none()

        if parent_level is None:
            return False

        return parent_level == proposed_level - 1
