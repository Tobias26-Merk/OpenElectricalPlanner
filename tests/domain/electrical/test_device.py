import pytest

from openep.domain.building.room import Room
from openep.domain.electrical.device import Device
from openep.domain.electrical.device_location import DeviceLocation
from openep.domain.electrical.mount_type import MountType
from openep.foundation.geometry.two_d.bounding_box import BoundingBox
from openep.foundation.geometry.two_d.point import Point
from openep.foundation.identifiers.entity_id import EntityId
from openep.foundation.units.length import Length


def create_room() -> Room:
    return Room(
        id=EntityId.new(),
        name="Living Room",
        boundary=BoundingBox(
            Point.origin(),
            Point(
                Length.from_meters(5),
                Length.from_meters(4),
            ),
        ),
    )


def create_location(room: Room) -> DeviceLocation:
    return DeviceLocation(
        room=room,
        position=Point(
            Length.from_meters(2),
            Length.from_meters(2),
        ),
        mount_type=MountType.WALL,
        mounting_height=Length.from_meters(1.05),
        rotation=0.0,
    )


def test_create_device():
    room = create_room()
    location = create_location(room)

    device = Device(
        id=EntityId.new(),
        name="Outlet",
        location=location,
    )

    assert device.name == "Outlet"
    assert device.location == location


def test_empty_name():
    room = create_room()
    location = create_location(room)

    with pytest.raises(ValueError):
        Device(
            id=EntityId.new(),
            name="",
            location=location,
        )


def test_device_str():
    room = create_room()
    location = create_location(room)

    device = Device(
        id=EntityId.new(),
        name="Outlet",
        location=location,
    )

    assert "Outlet" in str(device)
    assert room.name in str(device)