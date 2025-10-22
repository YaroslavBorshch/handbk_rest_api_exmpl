import datetime
import uuid
from dataclasses import dataclass, field


@dataclass
class OrganizationPhone:
    """датакласс под телефон организации"""

    phone_number: str
    organization_id: uuid.UUID

    created_at: datetime.datetime = field(default_factory=datetime.datetime.now)
    updated_at: datetime.datetime = field(default_factory=datetime.datetime.now)
    id: uuid.UUID = field(default_factory=uuid.uuid4)

