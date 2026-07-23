from __future__ import annotations

from dataclasses import dataclass

from openep.domain.electrical.device_location import DeviceLocation
from openep.domain.electrical.device_type import DeviceType
from openep.domain.electrical.value_objects import Load
from openep.foundation.base.entity import Entity
from openep.foundation.exceptions.electrical import (
    EmptyDeviceNameException,
)
from openep.foundation.identifiers.entity_id import EntityId


@dataclass(eq=False)
class Device(Entity):
    """
    Base class for all electrical devices.
    """

    id: EntityId
    name: str
    device_type: DeviceType
    location: DeviceLocation
    load: Load | None = None

    def __post_init__(self) -> None:
        if not self.name.strip():
            raise EmptyDeviceNameException()

    def __str__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"type='{self.device_type.value}', "
            f"name='{self.name}', "
            f"room='{self.location.room.name}')"
        )