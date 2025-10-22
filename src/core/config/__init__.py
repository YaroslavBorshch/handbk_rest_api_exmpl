from enum import Enum

from pydantic import Field

from src.core.config.base import BaseSettings
from src.core.config.database import DatabaseSettings
from src.core.config.log import LogSettings
from src.core.config.server import ServerSettings

from pathlib import Path

from src.utils.enums import AppType


class ApplicationEnvironment(str, Enum):
    LOCAL = "local"
    DEV = "dev"
    PROD = "prod"
    TEST = "test"


class ApplicationSettings(BaseSettings):
    api_key: str = Field(alias="API_KEY")
    project_name: str = Field(default="handbk", alias="PROJECT_NAME")
    app_type: AppType = Field(default=AppType.api, alias="APP_TYPE")

    app_version: str = Field(default="0.1.0", alias="APP_VERSION")
    root_dir: str = Field(
        default=str(Path(__file__).parents[2]), alias="ROOT_DIR"
    )

    db: DatabaseSettings = DatabaseSettings()
    log: LogSettings = LogSettings()
    server: ServerSettings = ServerSettings()
