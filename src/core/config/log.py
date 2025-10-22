from pydantic import Field

from src.core.config import BaseSettings


class LogSettings(BaseSettings):
    level: str = Field(alias="LOG_LEVEL", default="INFO")
