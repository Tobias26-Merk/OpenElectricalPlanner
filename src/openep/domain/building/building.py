from __future__ import annotations

from dataclasses import dataclass, field

from openep.domain.building.floor import Floor
from openep.foundation.base.entity import Entity
from openep.foundation.exceptions.building import (
    DuplicateFloorException,
    EmptyBuildingNameException,
    FloorNotFoundException,
)
from openep.foundation.identifiers.entity_id import EntityId


@dataclass(eq=False)
class Building(Entity):
    """
    Represents a building consisting of multiple floors.
    """

    id: EntityId
    name: str
    _floors: list[Floor] = field(default_factory=list)

    def __post_init__(self) -> None:
        if not self.name.strip():
            raise EmptyBuildingNameException()

    @property
    def floors(self) -> tuple[Floor, ...]:
        return tuple(self._floors)

    def add_floor(self, floor: Floor) -> None:
        if self.has_floor(floor.number):
            raise DuplicateFloorException()

        self._floors.append(floor)

    def remove_floor(self, number: int) -> None:
        floor = self.get_floor(number)
        self._floors.remove(floor)

    def get_floor(self, number: int) -> Floor:
        for floor in self._floors:
            if floor.number == number:
                return floor

        raise FloorNotFoundException()

    def has_floor(self, number: int) -> bool:
        return any(floor.number == number for floor in self._floors)