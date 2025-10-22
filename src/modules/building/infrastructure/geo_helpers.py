from decimal import Decimal

from geoalchemy2.elements import WKBElement, WKTElement
from geoalchemy2.shape import to_shape
from shapely.geometry import Point


def extract_coordinates(
    geom: WKBElement | WKTElement | str,
) -> tuple[Decimal, Decimal]:
    """получить широту и долготу из точки"""

    if isinstance(geom, str):
        coords = geom.replace("POINT(", "").replace(")", "").split()
        lon, lat = float(coords[0]), float(coords[1])
        return Decimal(str(lat)), Decimal(str(lon))

    shape = to_shape(geom)
    if isinstance(shape, Point):
        return Decimal(str(shape.y)), Decimal(str(shape.x))

    raise ValueError(f"Expected Point geometry, got {type(shape)}")


def create_point_wkt(longitude: Decimal, latitude: Decimal) -> str:
    """создание точки из координат"""

    return f"POINT({float(longitude)} {float(latitude)})"


def create_point_wktelement(
    longitude: Decimal, latitude: Decimal, srid: int = 4326
) -> WKTElement:
    """создание объекта геометрии из координат"""

    wkt = create_point_wkt(longitude, latitude)
    return WKTElement(wkt, srid=srid)
