from typing import Annotated
from typing import Literal
from dependency_injector.wiring import Provide, inject
from fastapi import Depends, Query, status

from src.dependency.container import Container
from src.dependency.auth import APIKeyAuth
from src.modules.building.usecase import router
from src.modules.building.usecase.get_list.impl import GetBuildingsListUseCase
from src.modules.building.infrastructure.dto import (
    BuildingListResponseDTO,
    BuildingResponseDTO,
)


@router.get(
    "/",
    name="Get Buildings List",
    summary="Получить список зданий с пагинацией",
    status_code=status.HTTP_200_OK,
    response_model=BuildingListResponseDTO,
)
@inject
async def get_buildings_list(
    _: bool = Depends(APIKeyAuth()),
    uc: GetBuildingsListUseCase = Depends(
        Provide[Container.get_buildings_list_use_case]
    ),
    # Пагинация
    limit: Annotated[
        int,
        Query(
            ge=1,
            le=1000,
            description="Максимальное количество возвращаемых записей",
        ),
    ] = 100,
    offset: Annotated[
        int, Query(ge=0, description="Количество записей для пропуска")
    ] = 0,
    order_by: Annotated[
        Literal["full_address", "created_at", "updated_at"],
        Query(
            alias="orderBy",
            description="Поле для сортировки (full_address, created_at, updated_at)",
        ),
    ] = "full_address",
    order_direction: Annotated[
        Literal["asc", "desc"],
        Query(
            alias="orderDirection",
            description="Направление сортировки (asc, desc)",
        ),
    ] = "asc",
) -> BuildingListResponseDTO:
    """
    # Получить список объектов

    **Требуется API-KEY аутентификация через заголовок X-API-Key**

    ___

    #### Успешный ответ:
    - total: общее количество объектов
    - items: список объектов (BuildingResponseDTO)

    #### Ошибки:
    - 401 Unauthorized: API key отсутствует или невалидный
    - 422 Unprocessable Entity: Некорректные параметры запроса
    - 500 Internal Server Error: Внутренняя ошибка сервера
    """

    buildings, total = await uc.invoke(
        limit=limit,
        offset=offset,
        order_by=order_by,
        order_direction=order_direction,
    )

    items = [
        BuildingResponseDTO.model_validate(building) for building in buildings
    ]

    return BuildingListResponseDTO(total=total, items=items)
