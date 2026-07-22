from __future__ import annotations

from dataclasses import dataclass

from openep.domain.building.room import Room
from openep.domain.electrical.mount_type import MountType
from openep.foundation.exceptions.electrical import (
    DeviceOutsideRoomException,
    InvalidMountingHeightException,
    InvalidRotationException,
)
from openep.foundation.geometry.two_d.point import Point
from openep.foundation.units.length import Length


@dataclass
class DeviceLocation:
    """
    Describes the physical installation location of an electrical device.
    """

    room: Room
    position: Point
    mount_type: MountType
    mounting_height: Length
    rotation: float

    def __post_init__(self) -> None:
        if not self.room.contains(self.position):
            raise DeviceOutsideRoomException()

        if self.mounting_height.to_meters() < 0:
            raise InvalidMountingHeightException()

        if not (0.0 <= self.rotation <= 360.0):
            raise InvalidRotationException()

    def move_to(self, position: Point) -> None:
        if not self.room.contains(position):
            raise DeviceOutsideRoomException()

        self.position = position