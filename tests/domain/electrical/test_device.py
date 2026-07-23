import pytest

from openep.domain.building.room import Room
from openep.domain.electrical.device import Device
from openep.domain.electrical.device_location import DeviceLocation
from openep.domain.electrical.device_type import DeviceType
from openep.domain.electrical.mount_type import MountType
from openep.foundation.exceptions.electrical import (
    EmptyDeviceNameException,
)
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

    device = Device(
        id=EntityId.new(),
        name="Outlet",
        device_type=DeviceType.OUTLET,
        location=create_location(room),
    )

    assert device.name == "Outlet"
    assert device.device_type is DeviceType.OUTLET
    assert device.location.room is room


def test_empty_name():
    room = create_room()

    with pytest.raises(EmptyDeviceNameException):
        Device(
            id=EntityId.new(),
            name="",
            device_type=DeviceType.OUTLET,
            location=create_location(room),
        )


def test_device_str():
    room = create_room()

    device = Device(
        id=EntityId.new(),
        name="Outlet",
        device_type=DeviceType.OUTLET,
        location=create_location(room),
    )

    text = str(device)

    assert "Outlet" in text
    assert "Living Room" in text
    assert "outlet" in text