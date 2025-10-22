from src.modules.tag.infrastructure import mapper as tag_mapper
from src.modules.building.infrastructure import mapper as building_mapper
from src.modules.organization.infrastructure import mapper as organization_mapper


def start_mapper():

    tag_mapper.start_mapper()
    building_mapper.start_mapper()
    organization_mapper.start_mapper()
