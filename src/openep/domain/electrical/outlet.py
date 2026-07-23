from __future__ import annotations

from dataclasses import dataclass

from openep.domain.electrical.device import Device
from openep.domain.electrical.device_location import DeviceLocation
from openep.domain.electrical.device_type import DeviceType
from openep.domain.electrical.value_objects import ElectricalRating
from openep.foundation.identifiers.entity_id import EntityId


@dataclass(init=False, eq=False)
class Outlet(Device):
    """
    Represents a generic electrical outlet.
    """

    electrical_rating: ElectricalRating

    def __init__(
        self,
        id: EntityId,
        name: str,
        location: DeviceLocation,
        electrical_rating: ElectricalRating,
    ) -> None:
        super().__init__(
            id=id,
            name=name,
            device_type=DeviceType.OUTLET,
            location=location,
        )
        self.electrical_rating = electrical_rating