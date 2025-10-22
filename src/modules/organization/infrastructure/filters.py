import uuid
from dataclasses import dataclass
from typing import Literal


@dataclass
class OrganizationFilters:
    """параметры фильтрации для списка организаций организаций"""

    # фильтры по таблице
    building_id: uuid.UUID | None = None
    tag_id: uuid.UUID | None = None
    tag_hierarchy: bool = False
    name: str | None = None

    # фильтр по радиусу
    latitude: float | None = None
    longitude: float | None = None
    radius: float | None = None

    # фильтр по прямоугольнику
    min_latitude: float | None = None
    max_latitude: float | None = None
    min_longitude: float | None = None
    max_longitude: float | None = None

    # пагинация и сортировка
    limit: int = 100
    offset: int = 0
    order_by: Literal["name", "created_at", "updated_at"] = "name"
    order_direction: Literal["asc", "desc"] = "asc"

    def has_radius_search(self) -> bool:
        """проверка на фильтр по радиусу"""

        return all(
            [
                self.latitude is not None,
                self.longitude is not None,
                self.radius is not None,
            ]
        )

    def has_bbox_search(self) -> bool:
        """проверка на фильтр по прямоугольнику"""

        return all(
            [
                self.min_latitude is not None,
                self.max_latitude is not None,
                self.min_longitude is not None,
                self.max_longitude is not None,
            ]
        )

    def has_geo_search(self) -> bool:
        """проверка есть ли один из фильтров по гео"""

        return self.has_radius_search() or self.has_bbox_search()
