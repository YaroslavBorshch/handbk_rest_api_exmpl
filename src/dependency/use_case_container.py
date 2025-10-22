from dependency_injector.containers import copy
from dependency_injector.providers import Factory

from src.dependency.uow_container import UowContainer
from src.modules.health_check.usecase.health.impl import (
    HealthCheckUseCase,
)
from src.modules.organization.usecase.get_by_id.impl import GetOrganizationByIdUseCase
from src.modules.organization.usecase.get_list.impl import GetOrganizationsListUseCase
from src.modules.building.usecase.get_list.impl import GetBuildingsListUseCase


@copy(UowContainer)
class UseCaseContainer(UowContainer):
    """юзкейсконтейнер"""

    # проверка здоровья
    health_check_use_case = Factory(
        HealthCheckUseCase,
        uow=UowContainer.health_check_uow,
    )


    # организация
    get_organization_by_id_use_case = Factory(
        GetOrganizationByIdUseCase,
        uow=UowContainer.organization_uow,
    )
    get_organizations_list_use_case = Factory(
        GetOrganizationsListUseCase,
        uow=UowContainer.organization_uow,
    )


    # объект
    get_buildings_list_use_case = Factory(
        GetBuildingsListUseCase,
        uow=UowContainer.building_uow,
    )