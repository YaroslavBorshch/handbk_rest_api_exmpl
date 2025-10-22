import uuid
from datetime import datetime
from decimal import Decimal

from pydantic import Field

from src.adapters.dto.base import BaseRequestDTO, BaseResponseDTO


class BuildingRequestDTO(BaseRequestDTO):
    """реквест на создание/обновление объекта"""

    full_address: str = Field(
        ...,
        min_length=1,
        max_length=500,
        alias="fullAddress",
        description="Building address",
    )
    name: str = Field(
        ...,
        min_length=1,
        max_length=255,
        alias="name",
        description="Building name",
    )
    latitude: Decimal = Field(
        ..., ge=-90, le=90, description="Latitude coordinate (-90 to 90)"
    )
    longitude: Decimal = Field(
        ..., ge=-180, le=180, description="Longitude coordinate (-180 to 180)"
    )


class BuildingResponseDTO(BaseResponseDTO):
    """ответ объекта"""

    id: uuid.UUID
    full_address: str = Field(alias="fullAddress")
    name: str | None
    latitude: Decimal
    longitude: Decimal
    created_at: datetime = Field(alias="createdAt")
    updated_at: datetime = Field(alias="updatedAt")


class SlimBuildingResponseDTO(BaseResponseDTO):
    """короткий ответ объекта"""

    id: uuid.UUID
    name: str


class BuildingListResponseDTO(BaseResponseDTO):
    """ответ списка объектов"""

    total: int
    items: list[BuildingResponseDTO]
