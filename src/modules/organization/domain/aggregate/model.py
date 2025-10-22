import datetime
import uuid
from dataclasses import dataclass, field
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from src.modules.tag.domain.aggregate.model import Tag
    from src.modules.building.domain.aggregate.model import Building
    from src.modules.organization.domain.value_objects import OrganizationPhone


@dataclass
class Organization:
    """датакласс организации"""

    name: str
    building_id: uuid.UUID

    created_at: datetime.datetime = field(default_factory=datetime.datetime.now)
    updated_at: datetime.datetime = field(default_factory=datetime.datetime.now)
    id: uuid.UUID = field(default_factory=uuid.uuid4)

    #
    phones: list["OrganizationPhone"] = field(default_factory=list, repr=False)
    building: "Building | None" = field(default=None, repr=False)
    tags: list["Tag"] = field(default_factory=list, repr=False)
