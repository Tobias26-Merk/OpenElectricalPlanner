from __future__ import annotations

from dataclasses import dataclass, field

from openep.domain.electrical.device import Device
from openep.foundation.base.entity import Entity
from openep.foundation.identifiers.entity_id import EntityId


@dataclass(eq=False)
class Circuit(Entity):
    """
    Represents an electrical circuit.
    """

    id: EntityId
    name: str
    devices: list[Device] = field(default_factory=list)

    def add_device(self, device: Device) -> None:
        """
        Adds a device to the circuit.
        """
        if device not in self.devices:
            self.devices.append(device)

    def remove_device(self, device: Device) -> None:
        """
        Removes a device from the circuit.
        """
        if device in self.devices:
            self.devices.remove(device)

    @property
    def device_count(self) -> int:
        return len(self.devices)

    def __str__(self) -> str:
        return (
            f"Circuit("
            f"name='{self.name}', "
            f"devices={self.device_count})"
        )