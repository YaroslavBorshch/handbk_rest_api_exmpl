from dependency_injector.wiring import Provide, inject
from fastapi import Depends, status

from src.dependency.container import Container
from src.modules.health_check.usecase import router
from src.modules.health_check.usecase.health.impl import (
    HealthCheckUseCase,
)


@router.get(
    "/",
    name="Health Check",
    summary="Проверка здоровья",
    status_code=status.HTTP_200_OK,
)
@inject
async def health_check(
    uc: HealthCheckUseCase = Depends(
        Provide[Container.health_check_use_case]
    ),
) -> dict:
    """
    # проверка здоровья

    проверяет успешность конекта к бд и гео расширения
    так же были ли проинициализированы стартовые таблицы и данные

    #### Успешный ответ:
    - 200 OK: Успешное выполнение запроса.

    #### Ошибки:
    - 500 Internal Server Error: Внутренняя ошибка сервера.
    """
    return await uc.invoke()
