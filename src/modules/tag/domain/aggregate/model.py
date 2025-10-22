import datetime
import uuid
from dataclasses import dataclass, field


@dataclass
class Tag:
    """датакласс для тега"""

    name: str
    level: int = 1
    parent_id: uuid.UUID | None = field(default=None)

    created_at: datetime.datetime = field(default_factory=datetime.datetime.now)
    updated_at: datetime.datetime = field(default_factory=datetime.datetime.now)
    id: uuid.UUID = field(default_factory=uuid.uuid4)

    # связи
    parent: "Tag | None" = field(default=None, repr=False)
    children: list["Tag"] = field(default_factory=list, repr=False)
