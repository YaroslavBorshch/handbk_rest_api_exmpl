import uuid

from dependency_injector.wiring import Provide, inject
from fastapi import Depends, status

from src.dependency.container import Container
from src.dependency.auth import APIKeyAuth
from src.modules.organization.usecase import router
from src.modules.organization.usecase.get_by_id.impl import GetOrganizationByIdUseCase
from src.modules.organization.infrastructure.dto import OrganizationDetailResponseDTO


@router.get(
    "/{organization_id}",
    name="Get Organization by ID",
    summary="Получить организацию по ID с подробной информацией",
    status_code=status.HTTP_200_OK,
    response_model=OrganizationDetailResponseDTO,
)
@inject
async def get_organization_by_id(
    organization_id: uuid.UUID,
    _: bool = Depends(APIKeyAuth()),
    uc: GetOrganizationByIdUseCase = Depends(Provide[Container.get_organization_by_id_use_case]),
) -> OrganizationDetailResponseDTO:
    """
    # Получить организацию по ID

    Возвращает подробную информацию об организации с подгруженными данными
    по связанным объектам и деятельностям

    **Требуется API-KEY аутентификация через заголовок X-API-Key**

    ___

    #### Параметры:
    - **organization_id**: UUID организации

    #### Успешный ответ:
    Возвращает объект OrganizationDetailResponseDTO с полной информацией.

    #### Ошибки:
    - 401 Unauthorized: API key отсутствует или невалидный
    - 404 Not Found: Организация с указанным ID не найдена
    - 500 Internal Server Error: Внутренняя ошибка сервера
    """
    organization = await uc.invoke(organization_id)

    return OrganizationDetailResponseDTO.model_validate(organization)

