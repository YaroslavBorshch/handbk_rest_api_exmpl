from fastapi import FastAPI, APIRouter

from src.modules.health_check.usecase import router as health_check_router
from src.modules.tag.usecase import router as tag_router
from src.modules.organization.usecase import router as organization_router
from src.modules.building.usecase import router as building_router
from src.utils.enums import AppType


def add_routes(app: FastAPI):
    router = APIRouter(
        prefix=f"/{app.container.settings.project_name}/{app.container.settings.app_type.value}",
    )
    router.include_router(health_check_router)

    if app.container.settings.app_type.value == AppType.api.value:
        router.include_router(tag_router)
        router.include_router(organization_router)
        router.include_router(building_router)

    app.include_router(router)
