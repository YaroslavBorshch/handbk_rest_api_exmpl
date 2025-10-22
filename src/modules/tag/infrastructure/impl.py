import uuid

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from src.modules.tag.domain.aggregate.model import Tag


class TagRepository:
    """репозиторий деятельностей"""

    def __init__(self, session: AsyncSession):
        self._session = session

    async def get_by_id(self, tag_id: uuid.UUID) -> Tag | None:
        result = await self._session.execute(
            select(Tag).where(Tag.id == tag_id)
        )
        return result.scalar_one_or_none()

    async def get_all(self) -> list[Tag]:
        result = await self._session.execute(select(Tag))
        return list(result.scalars().all())

    async def save(self, tag: Tag) -> Tag:
        self._session.add(tag)
        await self._session.flush()
        return tag

    async def delete(self, tag: Tag) -> None:
        await self._session.delete(tag)
        await self._session.flush()
