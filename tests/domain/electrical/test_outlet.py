import pytest

from openep.domain.building.room import Room
from openep.domain.electrical.device import Device
from openep.domain.electrical.device_location import DeviceLocation
from openep.domain.electrical.mount_type import MountType
from openep.domain.electrical.outlet import Outlet
from openep.domain.electrical.value_objects import (
    Current,
    CurrentType,
    ElectricalRating,
    Frequency,
    PhaseCount,
    Voltage,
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
        mounting_height=Length.from_meters(0.30),
        rotation=0.0,
    )


def create_rating() -> ElectricalRating:
    return ElectricalRating(
        voltage=Voltage.from_volts(230),
        current=Current.from_amperes(16),
        frequency=Frequency.from_hertz(50),
        phases=PhaseCount.SINGLE,
        current_type=CurrentType.AC,
    )


def test_create_outlet():
    room = create_room()

    outlet = Outlet(
        id=EntityId.new(),
        name="Socket 1",
        location=create_location(room),
        electrical_rating=create_rating(),
    )

    assert outlet.name == "Socket 1"
    assert outlet.location.room is room
    assert outlet.electrical_rating == create_rating()


def test_outlet_is_device():
    room = create_room()

    outlet = Outlet(
        id=EntityId.new(),
        name="Socket 1",
        location=create_location(room),
        electrical_rating=create_rating(),
    )

    assert isinstance(outlet, Device)


def test_outlet_string_representation():
    room = create_room()

    outlet = Outlet(
        id=EntityId.new(),
        name="Socket 1",
        location=create_location(room),
        electrical_rating=create_rating(),
    )

    assert "Socket 1" in str(outlet)