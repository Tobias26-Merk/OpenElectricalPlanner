import pytest

from openep.domain.building.room import Room
from openep.domain.electrical.device_location import DeviceLocation
from openep.domain.electrical.mount_type import MountType
from openep.foundation.exceptions.electrical import (
    DeviceOutsideRoomException,
    InvalidMountingHeightException,
    InvalidRotationException,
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


def test_create_device_location():
    room = create_room()

    location = DeviceLocation(
        room=room,
        position=Point(
            Length.from_meters(2),
            Length.from_meters(1),
        ),
        mount_type=MountType.WALL,
        mounting_height=Length.from_meters(1.05),
        rotation=0.0,
    )

    assert location.room is room
    assert location.mount_type is MountType.WALL
    assert location.mounting_height.to_meters() == pytest.approx(1.05)


def test_position_outside_room():
    room = create_room()

    with pytest.raises(DeviceOutsideRoomException):
        DeviceLocation(
            room=room,
            position=Point(
                Length.from_meters(10),
                Length.from_meters(10),
            ),
            mount_type=MountType.WALL,
            mounting_height=Length.from_meters(1),
            rotation=0.0,
        )


def test_negative_mounting_height():
    room = create_room()

    with pytest.raises(InvalidMountingHeightException):
        DeviceLocation(
            room=room,
            position=Point.origin(),
            mount_type=MountType.WALL,
            mounting_height=Length.from_meters(-1),
            rotation=0.0,
        )


def test_invalid_rotation_low():
    room = create_room()

    with pytest.raises(InvalidRotationException):
        DeviceLocation(
            room=room,
            position=Point.origin(),
            mount_type=MountType.WALL,
            mounting_height=Length.from_meters(1),
            rotation=-1.0,
        )


def test_invalid_rotation_high():
    room = create_room()

    with pytest.raises(InvalidRotationException):
        DeviceLocation(
            room=room,
            position=Point.origin(),
            mount_type=MountType.WALL,
            mounting_height=Length.from_meters(1),
            rotation=361.0,
        )


def test_move_inside_room():
    room = create_room()

    location = DeviceLocation(
        room=room,
        position=Point.origin(),
        mount_type=MountType.WALL,
        mounting_height=Length.from_meters(1),
        rotation=0.0,
    )

    location.move_to(
        Point(
            Length.from_meters(3),
            Length.from_meters(2),
        )
    )

    assert location.position.x.to_meters() == pytest.approx(3)
    assert location.position.y.to_meters() == pytest.approx(2)


def test_move_outside_room():
    room = create_room()

    location = DeviceLocation(
        room=room,
        position=Point.origin(),
        mount_type=MountType.WALL,
        mounting_height=Length.from_meters(1),
        rotation=0.0,
    )

    with pytest.raises(DeviceOutsideRoomException):
        location.move_to(
            Point(
                Length.from_meters(20),
                Length.from_meters(20),
            )
        )