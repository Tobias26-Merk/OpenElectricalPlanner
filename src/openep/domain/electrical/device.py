from dataclasses import dataclass

from openep.foundation.base.entity import Entity
from openep.foundation.identifiers.entity_id import EntityId
from openep.domain.electrical.device_location import DeviceLocation


@dataclass(eq=False)
class Device(Entity):
    id: EntityId
    name: str
    location: DeviceLocation

    def __post_init__(self) -> None:
        if not self.name.strip():
            raise ValueError("Device name must not be empty.")

    def __str__(self) -> str:
        return (
            f"Device(name='{self.name}', "
            f"room='{self.location.room.name}')"
        )