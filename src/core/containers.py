import os

from dependency_injector.containers import DeclarativeContainer
from dependency_injector.providers import Configuration, Singleton

from src.core.config import ApplicationSettings
from src.db.connection import AsyncDatabase
from src.dependency.auth import APIKeyAuth


class BaseContainer(DeclarativeContainer):
    settings = ApplicationSettings()

    config = Configuration()
    config.from_dict(
        dict(
            ApplicationSettings(
                _env_file=os.path.dirname(
                    os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
                )
                + "/.env"
            )
        )
    )

    db = Singleton(AsyncDatabase, db_uri=settings.db.asyncpg_uri)
    api_key_auth = Singleton(APIKeyAuth)
