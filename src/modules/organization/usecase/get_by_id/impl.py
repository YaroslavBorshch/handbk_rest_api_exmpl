import uuid

from loguru import logger
from src.db.transaction import async_transactional
from src.modules.organization.domain.aggregate.model import Organization
from src.modules.organization.infrastructure.uow import OrganizationUnitOfWork
from src.core.exceptions import NotFoundError


class GetOrganizationByIdUseCase:
    """получение организации по ID с подгруженными данными"""

    def __init__(self, uow: OrganizationUnitOfWork) -> None:
        self.uow = uow

    @async_transactional(read_only=True)
    async def invoke(self, organization_id: uuid.UUID) -> Organization:
        logger.debug(
            f"GetOrganizationByIdUseCase: Fetching organization with id={organization_id}"
        )

        organization = await self.uow.repository.get_by_id_with_related(
            organization_id
        )

        if not organization:
            logger.warning(
                f"GetOrganizationByIdUseCase: Organization with id={organization_id} not found"
            )
            raise NotFoundError(
                f"Organization with id {organization_id} not found"
            )

        logger.info(
            f"GetOrganizationByIdUseCase: Successfully retrieved organization '{organization.name}' (id={organization_id})"
        )

        return organization
