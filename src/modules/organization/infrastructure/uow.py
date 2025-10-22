from sqlalchemy.ext.asyncio import AsyncEngine

from src.db.base_uow import AsyncBaseUnitOfWork
from src.modules.tag.infrastructure.hierarchy_queries import (
    TagHierarchyQueries,
)
from src.modules.organization.infrastructure.impl import OrganizationRepository


class OrganizationUnitOfWork(AsyncBaseUnitOfWork):
    def __init__(self, engine: AsyncEngine) -> None:
        super().__init__(engine)
        self.repository: OrganizationRepository | None = None

    async def __aenter__(self):
        await super().__aenter__()

        tag_queries = TagHierarchyQueries(self.session)

        self.repository = OrganizationRepository(
            session=self.session, tag_queries=tag_queries
        )

        return self
