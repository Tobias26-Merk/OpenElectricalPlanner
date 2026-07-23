from openep.foundation.geometry.two_d.bounding_box import BoundingBox
from openep.foundation.geometry.two_d.point import Point
from openep.foundation.units.length import Length


def create_boundary() -> BoundingBox:
    return BoundingBox(
        Point.origin(),
        Point(
            Length.from_meters(5),
            Length.from_meters(4),
        ),
    )


def create_room() -> Room:
    return Room(
        id=EntityId.new(),
        name="Office",
        boundary=create_boundary(),
    )