import uuid
from typing import Protocol, TypeVar, final

import sqlalchemy as sa
from sqlalchemy import select, UnaryExpression
from sqlalchemy.ext.asyncio import AsyncSession

from src.db.base import Base

ModelT = TypeVar("ModelT", bound=Base)


class BaseAsyncRepository(Protocol[ModelT]):
    model: ModelT

    @final
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    @final
    def add(self, item: ModelT):
        self.session.add(item)

    @final
    async def add_many(self, items: list[ModelT]):
        self.session.add_all(items)

    @final
    async def delete(self, item: ModelT):
        await self.session.delete(item)

    @final
    async def get_by_id(self, id_: uuid.UUID) -> ModelT | None:
        stmt = select(self.model).where(self.model.id == id_)
        result = await self.session.execute(stmt)
        return result.scalar()

    @final
    def _get_order_by(self, **kw) -> UnaryExpression[ModelT]:
        order_by_column = kw.pop("order_by", "created_at")
        order_direction = kw.pop("order_direction", "desc")

        if order_direction == "asc":
            order_by = sa.asc(order_by_column)
        else:
            order_by = sa.desc(order_by_column)

        return order_by
