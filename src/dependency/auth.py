from fastapi import Security
from fastapi.security import APIKeyHeader

from src.core.config import ApplicationSettings
from src.core.exceptions import UnauthorizedError

api_key_header = APIKeyHeader(name="X-API-Key", auto_error=False)


class APIKeyAuth:
    def __init__(self) -> None:
        self.settings = ApplicationSettings()
        self.valid_api_key = self.settings.api_key

    def __call__(self, api_key: str | None = Security(api_key_header)) -> bool:
        if not api_key:
            raise UnauthorizedError("API key is missing")

        if api_key != self.valid_api_key:
            raise UnauthorizedError("Invalid API key")

        return True
