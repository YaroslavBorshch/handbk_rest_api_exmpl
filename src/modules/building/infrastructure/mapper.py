from sqlalchemy import event
from sqlalchemy.orm import InstanceState

from src.db.base import mapper_registry
from src.modules.building.domain.aggregate.model import Building
from src.modules.building.infrastructure.geo_helpers import (
    create_point_wktelement,
)
from src.persistance.building.entity import BuildingEntity


def start_mapper():
    """маппинг объектов"""

    building_entity_tbl = BuildingEntity.__table__

    mapper = mapper_registry.map_imperatively(
        Building,
        building_entity_tbl,
        exclude_properties=["location"],
    )

    @event.listens_for(mapper, "before_insert")
    @event.listens_for(mapper, "before_update")
    def generate_location_point(mapper, connection, target: Building):
        """генерация точки перед вставкой"""

        state: InstanceState = target._sa_instance_state
        point = create_point_wktelement(target.longitude, target.latitude)
        state.dict["location"] = point
