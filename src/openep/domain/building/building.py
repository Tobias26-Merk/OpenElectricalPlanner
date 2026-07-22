from __future__ import annotations

from dataclasses import dataclass, field

from openep.foundation.base.entity import Entity
from openep.foundation.identifiers.entity_id import EntityId


@dataclass(eq=False)
class Building(Entity):
    """
    Aggregate Root representing a building.
    """

    id: EntityId
    name: str
    _floors: list = field(default_factory=list, init=False, repr=False)

    @property
    def floors(self):
        return tuple(self._floors)

    @property
    def floor_count(self) -> int:
        return len(self._floors)

    def add_floor(self, floor) -> None:
        if floor in self._floors:
            raise ValueError("Floor already exists.")

        self._floors.append(floor)

    def remove_floor(self, floor) -> None:
        self._floors.remove(floor)

    def __str__(self) -> str:
        return f"Building(name='{self.name}')"