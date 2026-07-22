from __future__ import annotations

from dataclasses import dataclass

from openep.domain.electrical.device import Device
from openep.domain.electrical.device_location import DeviceLocation
from openep.foundation.identifiers.entity_id import EntityId


@dataclass(eq=False)
class Outlet(Device):
    """
    Represents a generic electrical outlet.
    """

    id: EntityId
    name: str
    location: DeviceLocation