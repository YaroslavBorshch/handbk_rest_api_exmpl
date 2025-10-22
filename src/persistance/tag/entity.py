import uuid

import sqlalchemy as sa
from sqlalchemy import UUID, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

from src.persistance.entity import BaseEntity


class TagEntity(BaseEntity):
    """деятельность"""

    __tablename__ = "tags"

    name: Mapped[str] = mapped_column(
        sa.String(255),
        nullable=False,
        index=True,
        comment="Tag name",
    )

    parent_id: Mapped[uuid.UUID | None] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("tags.id", ondelete="CASCADE"),
        nullable=True,
        index=True,
        comment="Parent tag ID",
    )

    level: Mapped[int] = mapped_column(
        sa.Integer,
        nullable=False,
        default=1,
        index=True,
        comment="Hierarchy level (1-3)",
    )

    __table_args__ = (
        sa.CheckConstraint(
            "level >= 1 AND level <= 3", name="check_tag_level"
        ),
        sa.Index("ix_tags_parent_level", "parent_id", "level"),
    )
