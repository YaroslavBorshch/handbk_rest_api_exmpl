import uuid

import sqlalchemy as sa
from sqlalchemy import ForeignKey, Table, UUID
from sqlalchemy.orm import Mapped, mapped_column

from src.persistance.entity import BaseEntity

# м2м для организаций и деятельностей
organization_tags = Table(
    "organization_tags",
    BaseEntity.metadata,
    sa.Column(
        "organization_id",
        UUID(as_uuid=True),
        ForeignKey("organizations.id", ondelete="CASCADE"),
        primary_key=True,
    ),
    sa.Column(
        "tag_id",
        UUID(as_uuid=True),
        ForeignKey("tags.id", ondelete="CASCADE"),
        primary_key=True,
        index=True,
    ),
)


class OrganizationEntity(BaseEntity):
    """организация"""

    __tablename__ = "organizations"

    name: Mapped[str] = mapped_column(
        sa.String(255),
        nullable=False,
        index=True,
        comment="Organization name",
    )

    building_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("buildings.id", ondelete="RESTRICT"),
        nullable=False,
        index=True,
        comment="Building ID",
    )

    __table_args__ = (
        sa.Index("ix_organizations_name_building", "name", "building_id"),
        sa.Index("ix_organizations_created_at", "created_at"),
        sa.Index("ix_organizations_updated_at", "updated_at"),
    )


class OrganizationPhoneEntity(BaseEntity):
    """таблица телефонов"""

    __tablename__ = "organization_phones"

    phone_number: Mapped[str] = mapped_column(
        sa.String(50),
        nullable=False,
        index=True,
        comment="Phone number",
    )

    organization_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("organizations.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
        comment="Organization ID",
    )

    __table_args__ = (
        sa.Index("ix_org_phones_org_phone", "organization_id", "phone_number"),
    )
