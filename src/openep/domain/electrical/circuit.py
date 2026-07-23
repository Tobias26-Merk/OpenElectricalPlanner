from __future__ import annotations

from dataclasses import dataclass, field

from openep.domain.electrical.cable.cable import Cable
from openep.domain.electrical.device import Device
from openep.domain.electrical.protection.breaker import Breaker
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
    breaker: Breaker | None = None
    cable: Cable | None = None

    def add_device(self, device: Device) -> None:
        if device not in self.devices:
            self.devices.append(device)

    def remove_device(self, device: Device) -> None:
        if device in self.devices:
            self.devices.remove(device)

    def assign_breaker(self, breaker: Breaker) -> None:
        self.breaker = breaker

    def assign_cable(self, cable: Cable) -> None:
        self.cable = cable

    @property
    def device_count(self) -> int:
        return len(self.devices)

    @property
    def has_breaker(self) -> bool:
        return self.breaker is not None

    @property
    def has_cable(self) -> bool:
        return self.cable is not None

    def __str__(self) -> str:
        return (
            f"Circuit("
            f"name='{self.name}', "
            f"devices={self.device_count})"
        )