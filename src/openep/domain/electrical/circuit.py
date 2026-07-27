from __future__ import annotations

from dataclasses import dataclass, field

from openep.domain.electrical.cable.cable import Cable
from openep.domain.electrical.cable.installation_conditions import (
    InstallationConditions,
)
from openep.domain.electrical.cable.installation_method import (
    InstallationMethod,
)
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

    installation_conditions: InstallationConditions = field(
        default_factory=lambda: InstallationConditions(
            method=InstallationMethod.C,
        )
    )

    def add_device(self, device: Device) -> None:
        if device not in self.devices:
            self.devices.append(device)

    def remove_device(self, device: Device) -> None:
        if device in self.devices:
            self.devices.remove(device)

    def clear_devices(self) -> None:
        self.devices.clear()

    def assign_breaker(self, breaker: Breaker) -> None:
        self.breaker = breaker

    def remove_breaker(self) -> None:
        self.breaker = None

    def assign_cable(self, cable: Cable) -> None:
        self.cable = cable

    def remove_cable(self) -> None:
        self.cable = None

    @property
    def device_count(self) -> int:
        return len(self.devices)

    @property
    def has_breaker(self) -> bool:
        return self.breaker is not None

    @property
    def has_cable(self) -> bool:
        return self.cable is not None

    @property
    def is_empty(self) -> bool:
        return self.device_count == 0

    def __str__(self) -> str:
        return (
            f"Circuit("
            f"name='{self.name}', "
            f"devices={self.device_count})"
        )