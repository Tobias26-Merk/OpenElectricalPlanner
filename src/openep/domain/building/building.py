from __future__ import annotations

from dataclasses import dataclass, field

from openep.domain.building.floor import Floor
from openep.foundation.base.entity import Entity
from openep.foundation.identifiers.entity_id import EntityId


@dataclass(eq=False)
class Building(Entity):
    """
    Aggregate Root representing a building.
    """

    id: EntityId
    name: str

    _floors: list[Floor] = field(
        default_factory=list,
        init=False,
        repr=False,
    )

    def __post_init__(self) -> None:
        if not self.name.strip():
            raise ValueError("Building name must not be empty.")

    @property
    def floors(self) -> tuple[Floor, ...]:
        """
        Returns all floors.
        """
        return tuple(self._floors)

    @property
    def floor_count(self) -> int:
        """
        Returns the number of floors.
        """
        return len(self._floors)

    def add_floor(self, floor: Floor) -> None:
        """
        Adds a floor to the building.
        """
        if floor in self._floors:
            raise ValueError("Floor already exists.")

        if self.has_floor(floor.number):
            raise ValueError(
                f"Floor number {floor.number} already exists."
            )

        self._floors.append(floor)

    def remove_floor(self, floor: Floor) -> None:
        """
        Removes a floor from the building.
        """
        self._floors.remove(floor)

    def get_floor(self, number: int) -> Floor | None:
        """
        Returns the floor with the specified number.
        """
        for floor in self._floors:
            if floor.number == number:
                return floor

        return None

    def has_floor(self, number: int) -> bool:
        """
        Returns True if the floor exists.
        """
        return self.get_floor(number) is not None

    def __str__(self) -> str:
        return (
            f"Building("
            f"name='{self.name}', "
            f"floors={self.floor_count})"
        )