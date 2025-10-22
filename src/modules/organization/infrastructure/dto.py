import uuid
from datetime import datetime
from typing import Any

from pydantic import Field, field_validator

from src.adapters.dto.base import BaseRequestDTO, BaseResponseDTO
from src.modules.building.infrastructure.dto import BuildingResponseDTO
from src.modules.tag.infrastructure.dto import TagResponseDTO


class SlimPhoneDTO(BaseRequestDTO):
    """Короткий ответ телефона"""

    phone_number: str = Field(
        ..., min_length=5, max_length=50, alias="phoneNumber"
    )


class OrganizationRequestDTO(BaseRequestDTO):
    """Запрос на создание/обновление организации"""

    name: str = Field(..., min_length=1, max_length=255)
    phones: list[SlimPhoneDTO] = Field(..., min_length=1)
    building_id: uuid.UUID = Field(..., alias="buildingId")
    tag_ids: list[uuid.UUID] = Field(
        default_factory=list, alias="tagIds"
    )


class PhoneResponseDTO(BaseResponseDTO):
    """респонс списка телефонов"""

    id: uuid.UUID
    phone_number: str = Field(alias="phoneNumber")
    organization_id: uuid.UUID = Field(alias="organizationId")


class OrganizationResponseDTO(BaseResponseDTO):
    """ответ организации"""

    id: uuid.UUID
    name: str | None
    phones: list[PhoneResponseDTO]
    building_id: uuid.UUID = Field(alias="buildingId")
    created_at: datetime = Field(alias="createdAt")
    updated_at: datetime = Field(alias="updatedAt")


# TODO:: потенциально здесь излишняя информация для списка, но пусть будет
class OrganizationItemForListResponseDTO(OrganizationResponseDTO):
    """ответ организации для списка"""

    building: BuildingResponseDTO | None = Field(
        None, description="Building details with full address and coordinates"
    )
    tags: list[TagResponseDTO] = Field(
        default_factory=list, description="List of associated tags"
    )
    phones: list[str] = Field(
        default_factory=list, description="List of phone numbers"
    )

    @field_validator("phones", mode="before")
    @classmethod
    def convert_phones(cls, phones: Any) -> list[str]:
        if not phones:
            return []

        return [
            phone.phone_number if hasattr(phone, "phone_number") else str(phone)
            for phone in phones
        ]


class OrganizationListResponseDTO(BaseResponseDTO):
    """список организаций"""

    total: int
    items: list[OrganizationItemForListResponseDTO]


class OrganizationDetailResponseDTO(BaseResponseDTO):
    """подробная информация об организации с подгруженными данными"""

    id: uuid.UUID
    name: str
    phones: list[str] = Field(
        default_factory=list, description="List of phone numbers"
    )
    building: BuildingResponseDTO | None = Field(
        None, description="Building details with full address and coordinates"
    )
    tags: list[TagResponseDTO] = Field(
        default_factory=list, description="List of associated tags"
    )
    created_at: datetime = Field(alias="createdAt")
    updated_at: datetime = Field(alias="updatedAt")

    # оставим только список номеров
    @field_validator("phones", mode="before")
    @classmethod
    def convert_phones(cls, phones: Any) -> list[str]:
        if not phones:
            return []

        return [
            phone.phone_number if hasattr(phone, "phone_number") else str(phone)
            for phone in phones
        ]
