from sqlalchemy.orm import relationship

from src.db.base import mapper_registry
from src.modules.tag.domain.aggregate.model import Tag
from src.modules.building.domain.aggregate.model import Building
from src.modules.organization.domain.aggregate.model import Organization
from src.modules.organization.domain.value_objects import OrganizationPhone
from src.persistance.organization.entity import (
    OrganizationEntity,
    OrganizationPhoneEntity,
    organization_tags,
)


def start_mapper():
    organization_entity_tbl = OrganizationEntity.__table__
    phone_entity_tbl = OrganizationPhoneEntity.__table__


    mapper_registry.map_imperatively(
        OrganizationPhone,
        phone_entity_tbl,
    )

    mapper_registry.map_imperatively(
        Organization,
        organization_entity_tbl,
        properties={

            "phones": relationship(
                OrganizationPhone,
                lazy="selectin",
                cascade="all, delete-orphan",
            ),

            "building": relationship(
                Building,
                lazy="joined",
            ),
            "tags": relationship(
                Tag,
                secondary=organization_tags,
                lazy="selectin",
            ),
        },
    )

