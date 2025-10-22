from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncEngine

from src.db.base_uow import AsyncBaseUnitOfWork


class HealthCheckUnitOfWork(AsyncBaseUnitOfWork):
    """проверка конектов"""

    def __init__(self, engine: AsyncEngine) -> None:
        super().__init__(engine)

    async def check_database(self) -> dict[str, str | bool]:
        """бд"""
        try:
            async with self:
                result = await self.session.execute(
                    text("SELECT version(), current_database()")
                )
                row = result.fetchone()

                if row:
                    version_info = row[0]
                    db_name = row[1]

                    return {
                        "status": "healthy",
                        "database": db_name,
                        "version": (
                            version_info.split(",")[0]
                            if version_info
                            else "unknown"
                        ),
                        "connected": True,
                    }

                return {
                    "status": "unhealthy",
                    "connected": False,
                    "error": "No response from database",
                }

        except Exception as e:
            return {
                "status": "unhealthy",
                "connected": False,
                "error": str(e),
            }

    async def check_postgis(self) -> dict[str, str | bool]:
        """гео дополнение"""
        try:
            async with self:
                result = await self.session.execute(
                    text("SELECT PostGIS_version()")
                )
                row = result.fetchone()

                if row:
                    return {
                        "available": True,
                        "version": row[0],
                    }

                return {
                    "available": False,
                    "version": None,
                }

        except Exception:
            return {
                "available": False,
                "version": None,
            }
