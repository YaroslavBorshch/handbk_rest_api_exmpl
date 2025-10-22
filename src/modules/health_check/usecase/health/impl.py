import datetime

from loguru import logger
from src.core.config import ApplicationSettings
from src.modules.health_check.infrastructure.uow import HealthCheckUnitOfWork


class HealthCheckUseCase:
    """проверка здоровья"""

    def __init__(self, uow: HealthCheckUnitOfWork) -> None:
        self.uow = uow
        self.settings = ApplicationSettings()

    async def invoke(self) -> dict:
        """проверка здоровья"""
        logger.debug("HealthCheckUseCase: Performing health check")

        # получаем бд
        db_status = await self.uow.check_database()

        # получаем гео
        postgis_status = await self.uow.check_postgis()

        overall_status = (
            "healthy" if db_status.get("connected") else "unhealthy"
        )

        if overall_status == "healthy":
            logger.info("HealthCheckUseCase: System is healthy")
        else:
            logger.warning(
                f"HealthCheckUseCase: System is unhealthy - "
                f"DB: {db_status}, PostGIS: {postgis_status}"
            )

        return {
            "status": overall_status,
            "timestamp": datetime.datetime.now(
                datetime.timezone.utc
            ).isoformat(),
            "version": self.settings.app_version,
            "service": self.settings.project_name,
            "database": db_status,
            "postgis": postgis_status,
        }
