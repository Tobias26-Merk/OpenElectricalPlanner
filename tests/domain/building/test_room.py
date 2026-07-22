import pytest

from openep.domain.building.room import Room
from openep.foundation.exceptions.building import (
    EmptyRoomNameException,
)
from openep.foundation.geometry.two_d.bounding_box import BoundingBox
from openep.foundation.geometry.two_d.point import Point
from openep.foundation.identifiers.entity_id import EntityId
from openep.foundation.units.length import Length


def create_boundary() -> BoundingBox:
    return BoundingBox(
        Point.origin(),
        Point(
            Length.from_meters(5),
            Length.from_meters(4),
        ),
    )


def test_create_room():
    room = Room(
        id=EntityId.new(),
        name="Living Room",
        boundary=create_boundary(),
    )

    assert room.name == "Living Room"
    assert room.width.to_meters() == pytest.approx(5.0)
    assert room.height.to_meters() == pytest.approx(4.0)


def test_empty_room_name():
    with pytest.raises(EmptyRoomNameException):
        Room(
            id=EntityId.new(),
            name="",
            boundary=create_boundary(),
        )


def test_room_contains_point():
    room = Room(
        id=EntityId.new(),
        name="Living Room",
        boundary=create_boundary(),
    )

    assert room.contains(
        Point(
            Length.from_meters(2),
            Length.from_meters(2),
        )
    )


def test_room_does_not_contain_point():
    room = Room(
        id=EntityId.new(),
        name="Living Room",
        boundary=create_boundary(),
    )

    assert not room.contains(
        Point(
            Length.from_meters(10),
            Length.from_meters(10),
        )
    )