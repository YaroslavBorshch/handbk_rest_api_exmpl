import uuid
from datetime import datetime

from pydantic import Field

from src.adapters.dto.base import BaseRequestDTO, BaseResponseDTO


class TagRequestDTO(BaseRequestDTO):
    """реквест на создание/обновление деятельности"""

    name: str = Field(..., min_length=1, max_length=255)
    parent_id: uuid.UUID | None = Field(None, alias="parentId")
    level: int = Field(1, ge=1, le=3)


class TagResponseDTO(BaseResponseDTO):
    """ответ деятельности"""

    id: uuid.UUID
    name: str
    parent_id: uuid.UUID | None = Field(None, alias="parentId")
    level: int
    created_at: datetime = Field(alias="createdAt")
    updated_at: datetime = Field(alias="updatedAt")


class SlimTagResponseDTO(BaseResponseDTO):
    """короткий ответ деятельности"""

    id: uuid.UUID
    name: str


class TagListResponseDTO(BaseResponseDTO):
    """ответ списка деятельностей"""

    total: int
    items: list[TagResponseDTO]
