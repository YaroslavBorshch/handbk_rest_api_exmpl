import uuid
from typing import Annotated, Literal

from dependency_injector.wiring import Provide, inject
from fastapi import Depends, Query, status

from src.dependency.container import Container
from src.dependency.auth import APIKeyAuth
from src.modules.organization.usecase import router
from src.modules.organization.usecase.get_list.impl import (
    GetOrganizationsListUseCase,
)
from src.modules.organization.infrastructure.dto import (
    OrganizationItemForListResponseDTO,
    OrganizationListResponseDTO,
)


@router.get(
    "/",
    name="Get Organizations List",
    summary="Получить список организаций с фильтрацией",
    status_code=status.HTTP_200_OK,
    response_model=OrganizationListResponseDTO,
)
@inject
async def get_organizations_list(
    _: bool = Depends(APIKeyAuth()),
    uc: GetOrganizationsListUseCase = Depends(
        Provide[Container.get_organizations_list_use_case]
    ),
    # Фильтр по зданию
    building_id: Annotated[
        uuid.UUID | None,
        Query(
            alias="buildingId",
            description="UUID здания для фильтрации организаций",
        ),
    ] = None,
    # Фильтр по виду деятельности
    tag_id: Annotated[
        uuid.UUID | None,
        Query(
            alias="tagId",
            description="UUID вида деятельности для фильтрации",
        ),
    ] = None,
    # Поиск по иерархии активностей
    tag_hierarchy: Annotated[
        bool,
        Query(
            alias="tagHierarchy",
            description="Включить все дочерние виды деятельности в поиск (иерархический поиск)",
        ),
    ] = False,
    # Поиск по названию
    name: Annotated[
        str | None,
        Query(
            min_length=1,
            max_length=255,
            description="Поиск организаций по названию (частичное совпадение)",
        ),
    ] = None,
    # Геопоиск: радиус
    latitude: Annotated[
        float | None,
        Query(
            ge=-90.0, le=90.0, description="Широта точки для поиска в радиусе"
        ),
    ] = None,
    longitude: Annotated[
        float | None,
        Query(
            ge=-180.0,
            le=180.0,
            description="Долгота точки для поиска в радиусе",
        ),
    ] = None,
    radius: Annotated[
        float | None, Query(gt=0.0, description="Радиус поиска в метрах")
    ] = None,
    # Геопоиск: прямоугольная область
    min_latitude: Annotated[
        float | None,
        Query(
            alias="minLatitude",
            ge=-90.0,
            le=90.0,
            description="Минимальная широта прямоугольной области",
        ),
    ] = None,
    max_latitude: Annotated[
        float | None,
        Query(
            alias="maxLatitude",
            ge=-90.0,
            le=90.0,
            description="Максимальная широта прямоугольной области",
        ),
    ] = None,
    min_longitude: Annotated[
        float | None,
        Query(
            alias="minLongitude",
            ge=-180.0,
            le=180.0,
            description="Минимальная долгота прямоугольной области",
        ),
    ] = None,
    max_longitude: Annotated[
        float | None,
        Query(
            alias="maxLongitude",
            ge=-180.0,
            le=180.0,
            description="Максимальная долгота прямоугольной области",
        ),
    ] = None,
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
        Literal["name", "created_at", "updated_at"],
        Query(
            alias="orderBy",
            description="Поле для сортировки (name, created_at, updated_at)",
        ),
    ] = "name",
    order_direction: Annotated[
        Literal["asc", "desc"],
        Query(
            alias="orderDirection",
            description="Направление сортировки (asc, desc)",
        ),
    ] = "asc",
) -> OrganizationListResponseDTO:
    """
    # Получить список организаций с фильтрами

    Возвращает список организаций с возможностью фильтрации по различным параметрам:

    ## Доступные фильтры:

    ### 1. Фильтр по зданию
    - **buildingId**: список всех организаций находящихся в конкретном здании

    ### 2. Фильтр по виду деятельности
    - **tagId**: список всех организаций, которые относятся к указанному виду деятельности
    - **tagHierarchy**: Включить иерархический поиск искать организации по виду деятельности.
    Например, поиск по виду деятельности «Еда», которая находится на первом уровне дерева,
    и чтобы нашлись все организации, которые относятся к видам деятельности, лежащим внутри.
    Т.е. в результатах поиска должны отобразиться организации с видом деятельности Еда,
    Мясная продукция, Молочная продукция.


    ### 3. список организаций, которые находятся в заданном радиусе относительно указанной точки на карте
    - **latitude**, **longitude**, **radius**: Найти организации в указанном радиусе от точки
      - Все три параметра должны быть указаны вместе
      - radius в метрах

    ### 4. список организаций, которые находятся в заданной прямоугольной области
    - **minLatitude**, **maxLatitude**, **minLongitude**, **maxLongitude**: Найти организации в прямоугольной области
      - Все четыре параметра должны быть указаны вместе

    ### 5. Поиск по названию
    - **name**: Поиск организаций по названию (частичное совпадение, регистронезависимый)

    ### 6. Пагинация
    - **limit**: Количество записей на странице (по умолчанию 100, макс. 1000)
    - **offset**: Пропустить указанное количество записей

    ### 7. Сортировка
    - **orderBy**: Поле для сортировки (name, created_at, updated_at)
    - **orderDirection**: Направление сортировки (asc, desc)

    **Требуется API-KEY аутентификация через заголовок X-API-Key**

    ___

    #### Успешный ответ:
    Возвращает объект OrganizationListResponseDTO с:
    - total: общее количество найденных организаций
    - items: список организаций (OrganizationResponseDTO)

    #### Ошибки:
    - 401 Unauthorized: API key отсутствует или невалидный
    - 422 Unprocessable Entity: Некорректные параметры запроса
    - 500 Internal Server Error: Внутренняя ошибка сервера
    """
    # Get domain models from use case
    organizations, total = await uc.invoke(
        building_id=building_id,
        tag_id=tag_id,
        tag_hierarchy=tag_hierarchy,
        name=name,
        latitude=latitude,
        longitude=longitude,
        radius=radius,
        min_latitude=min_latitude,
        max_latitude=max_latitude,
        min_longitude=min_longitude,
        max_longitude=max_longitude,
        limit=limit,
        offset=offset,
        order_by=order_by,
        order_direction=order_direction,
    )

    # Convert domain models to DTOs at API layer
    items = [
        OrganizationItemForListResponseDTO.model_validate(org)
        for org in organizations
    ]

    return OrganizationListResponseDTO(total=total, items=items)
