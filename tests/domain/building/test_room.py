import pytest

from openep.domain.building.room import Room
from openep.foundation.geometry.two_d.boundary import Boundary
from openep.foundation.geometry.two_d.bounding_box import BoundingBox
from openep.foundation.geometry.two_d.point import Point
from openep.foundation.identifiers.entity_id import EntityId
from openep.foundation.units.area import Area
from openep.foundation.units.length import Length


class DummyBoundary(Boundary):
    @property
    def area(self):
        return Area.from_square_meters(10)

    @property
    def width(self):
        return Length.from_meters(2)

    @property
    def height(self):
        return Length.from_meters(5)

    @property
    def center(self):
        return Point(
            Length.from_meters(1),
            Length.from_meters(2.5),
        )

    def contains(self, point):
        return True


def test_room_accepts_boundary_interface():
    room = Room(
        id=EntityId.new(),
        name="Test",
        boundary=DummyBoundary(),
    )

    assert room.area.to_square_meters() == 10