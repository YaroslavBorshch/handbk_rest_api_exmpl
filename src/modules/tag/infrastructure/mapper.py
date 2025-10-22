from sqlalchemy.orm import relationship

from src.db.base import mapper_registry
from src.modules.tag.domain.aggregate.model import Tag
from src.persistance.tag.entity import TagEntity


def start_mapper():
    """мапинг деятельностей"""
    tag_entity_tbl = TagEntity.__table__

    mapper_registry.map_imperatively(
        Tag,
        tag_entity_tbl,
        properties={
            "children": relationship(
                Tag,
                foreign_keys=[tag_entity_tbl.c.parent_id],
                back_populates="parent",
                lazy="selectin",
            ),
            "parent": relationship(
                Tag,
                remote_side=[tag_entity_tbl.c.id],
                foreign_keys=[tag_entity_tbl.c.parent_id],
                back_populates="children",
                lazy="joined",
            ),
        },
    )
