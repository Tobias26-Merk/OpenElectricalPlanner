import pytest

from openep.domain.building.floor import Floor
from openep.domain.building.room import Room
from openep.foundation.exceptions.building import (
    DuplicateRoomException,
    EmptyFloorNameException,
    RoomNotFoundException,
)
from openep.foundation.geometry.two_d.bounding_box import BoundingBox
from openep.foundation.geometry.two_d.point import Point
from openep.foundation.identifiers.entity_id import EntityId
from openep.foundation.units.length import Length


def create_room(name: str) -> Room:
    return Room(
        id=EntityId.new(),
        name=name,
        boundary=BoundingBox(
            Point.origin(),
            Point(
                Length.from_meters(5),
                Length.from_meters(4),
            ),
        ),
    )


def test_create_floor():
    floor = Floor(
        id=EntityId.new(),
        number=0,
        name="Ground Floor",
    )

    assert floor.number == 0
    assert floor.name == "Ground Floor"
    assert floor.rooms == ()


def test_empty_floor_name():
    with pytest.raises(EmptyFloorNameException):
        Floor(
            id=EntityId.new(),
            number=0,
            name="",
        )


def test_add_room():
    floor = Floor(
        id=EntityId.new(),
        number=0,
        name="Ground Floor",
    )

    room = create_room("Living Room")

    floor.add_room(room)

    assert floor.has_room("Living Room")


def test_duplicate_room():
    floor = Floor(
        id=EntityId.new(),
        number=0,
        name="Ground Floor",
    )

    room = create_room("Living Room")

    floor.add_room(room)

    with pytest.raises(DuplicateRoomException):
        floor.add_room(create_room("Living Room"))


def test_get_room():
    floor = Floor(
        id=EntityId.new(),
        number=0,
        name="Ground Floor",
    )

    room = create_room("Kitchen")

    floor.add_room(room)

    assert floor.get_room("Kitchen") is room


def test_get_missing_room():
    floor = Floor(
        id=EntityId.new(),
        number=0,
        name="Ground Floor",
    )

    with pytest.raises(RoomNotFoundException):
        floor.get_room("Bedroom")


def test_remove_room():
    floor = Floor(
        id=EntityId.new(),
        number=0,
        name="Ground Floor",
    )

    room = create_room("Office")

    floor.add_room(room)

    floor.remove_room("Office")

    assert not floor.has_room("Office")


def test_remove_missing_room():
    floor = Floor(
        id=EntityId.new(),
        number=0,
        name="Ground Floor",
    )

    with pytest.raises(RoomNotFoundException):
        floor.remove_room("Bathroom")


def test_has_room():
    floor = Floor(
        id=EntityId.new(),
        number=0,
        name="Ground Floor",
    )

    floor.add_room(create_room("Hall"))

    assert floor.has_room("Hall")
    assert not floor.has_room("Garage")