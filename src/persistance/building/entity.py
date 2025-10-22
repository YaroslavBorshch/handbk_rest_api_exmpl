from decimal import Decimal

import sqlalchemy as sa
from geoalchemy2 import Geometry
from sqlalchemy.orm import Mapped, mapped_column

from src.persistance.entity import BaseEntity


class BuildingEntity(BaseEntity):
    """объект"""

    __tablename__ = "buildings"

    full_address: Mapped[str] = mapped_column(
        sa.String(500),
        nullable=False,
        index=True,
        comment="Full address",
    )

    name: Mapped[str] = mapped_column(
        sa.String(255),
        nullable=True,
        index=True,
        comment="Name",
    )

    latitude: Mapped[Decimal] = mapped_column(
        sa.Numeric(precision=10, scale=7),
        nullable=False,
        comment="Latitude coordinate",
    )

    longitude: Mapped[Decimal] = mapped_column(
        sa.Numeric(precision=10, scale=7),
        nullable=False,
        comment="Longitude coordinate",
    )

    location: Mapped[str] = mapped_column(
        Geometry(geometry_type="POINT", srid=4326, spatial_index=True),
        nullable=True,
        comment="PostGIS Point",
    )
