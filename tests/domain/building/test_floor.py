import pytest

from openep.domain.building.floor import Floor
from openep.domain.building.room import Room
from openep.foundation.geometry.two_d.bounding_box import BoundingBox
from openep.foundation.geometry.two_d.point import Point
from openep.foundation.identifiers.entity_id import EntityId
from openep.foundation.units.length import Length


def create_room(name: str = "Wohnzimmer") -> Room:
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


def test_floor_creation():
    floor = Floor(
        id=EntityId.new(),
        number=0,
        name="EG",
    )

    assert floor.number == 0
    assert floor.name == "EG"
    assert floor.room_count == 0


def test_negative_floor_number():
    with pytest.raises(ValueError):
        Floor(
            id=EntityId.new(),
            number=-1,
            name="Invalid",
        )


def test_empty_floor_name():
    with pytest.raises(ValueError):
        Floor(
            id=EntityId.new(),
            number=0,
            name="",
        )


def test_add_room():
    floor = Floor(
        id=EntityId.new(),
        number=0,
        name="EG",
    )

    room = create_room()

    floor.add_room(room)

    assert floor.room_count == 1
    assert room in floor.rooms


def test_remove_room():
    floor = Floor(
        id=EntityId.new(),
        number=0,
        name="EG",
    )

    room = create_room()

    floor.add_room(room)
    floor.remove_room(room)

    assert floor.room_count == 0


def test_duplicate_room():
    floor = Floor(
        id=EntityId.new(),
        number=0,
        name="EG",
    )

    room = create_room()

    floor.add_room(room)

    with pytest.raises(ValueError):
        floor.add_room(room)


def test_get_room():
    floor = Floor(
        id=EntityId.new(),
        number=0,
        name="EG",
    )

    room = create_room("Küche")

    floor.add_room(room)

    assert floor.get_room("Küche") == room


def test_has_room():
    floor = Floor(
        id=EntityId.new(),
        number=0,
        name="EG",
    )

    room = create_room("Bad")

    floor.add_room(room)

    assert floor.has_room("Bad")
    assert not floor.has_room("Garage")


def test_floor_str():
    floor = Floor(
        id=EntityId.new(),
        number=1,
        name="OG",
    )

    assert "OG" in str(floor)