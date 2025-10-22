from dependency_injector import providers
from dependency_injector.containers import copy

from src.core.containers import BaseContainer
from src.modules.health_check.infrastructure.uow import HealthCheckUnitOfWork
from src.modules.organization.infrastructure.uow import OrganizationUnitOfWork
from src.modules.building.infrastructure.uow import BuildingUnitOfWork


@copy(BaseContainer)
class UowContainer(BaseContainer):
    health_check_uow = providers.Factory(
        HealthCheckUnitOfWork, engine=BaseContainer.db.provided.engine
    )

    organization_uow = providers.Factory(
        OrganizationUnitOfWork, engine=BaseContainer.db.provided.engine
    )

    building_uow = providers.Factory(
        BuildingUnitOfWork, engine=BaseContainer.db.provided.engine
    )
