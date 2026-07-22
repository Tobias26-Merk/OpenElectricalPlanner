from __future__ import annotations

from dataclasses import dataclass

from openep.domain.building.room import Room
from openep.domain.electrical.mount_type import MountType
from openep.foundation.geometry.two_d.point import Point
from openep.foundation.units.length import Length


@dataclass
class DeviceLocation:
    room: Room
    position: Point
    mount_type: MountType
    mounting_height: Length
    rotation: float

    def __post_init__(self) -> None:
        if not self.room.contains(self.position):
            raise ValueError(
                "Device position must be inside the assigned room."
            )

        if self.mounting_height.to_meters() < 0:
            raise ValueError(
                "Mounting height must not be negative."
            )

        if not (0.0 <= self.rotation <= 360.0):
            raise ValueError(
                "Rotation must be between 0 and 360 degrees."
            )

    def move_to(self, position: Point) -> None:
        if not self.room.contains(position):
            raise ValueError(
                "Device position must remain inside the assigned room."
            )

        self.position = position