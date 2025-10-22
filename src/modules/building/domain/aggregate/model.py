import datetime
import uuid
from dataclasses import dataclass, field
from decimal import Decimal


@dataclass
class Building:
    """датакласс для объекта"""

    full_address: str
    name: str | None
    latitude: Decimal
    longitude: Decimal

    created_at: datetime.datetime = field(default_factory=datetime.datetime.now)
    updated_at: datetime.datetime = field(default_factory=datetime.datetime.now)
    id: uuid.UUID = field(default_factory=uuid.uuid4)

    def __post_init__(self):
        """валидация координат"""

        if not isinstance(self.latitude, Decimal):
            self.latitude = Decimal(str(self.latitude))
        if not isinstance(self.longitude, Decimal):
            self.longitude = Decimal(str(self.longitude))

        if not -90 <= self.latitude <= 90:
            raise ValueError(
                f"Latitude must be between -90 and 90, got {self.latitude}"
            )
        if not -180 <= self.longitude <= 180:
            raise ValueError(
                f"Longitude must be between -180 and 180, got {self.longitude}"
            )
