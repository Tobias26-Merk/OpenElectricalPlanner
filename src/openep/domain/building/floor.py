from __future__ import annotations

from dataclasses import dataclass, field

from openep.domain.building.room import Room
from openep.foundation.base.entity import Entity
from openep.foundation.identifiers.entity_id import EntityId


@dataclass(eq=False)
class Floor(Entity):
    """
    Represents one floor within a building.
    """

    id: EntityId
    number: int
    name: str

    _rooms: list[Room] = field(
        default_factory=list,
        init=False,
        repr=False,
    )

    def __post_init__(self) -> None:
        if self.number < 0:
            raise ValueError("Floor number must be >= 0.")

        if not self.name.strip():
            raise ValueError("Floor name must not be empty.")

    @property
    def rooms(self) -> tuple[Room, ...]:
        """
        Returns all rooms.
        """
        return tuple(self._rooms)

    @property
    def room_count(self) -> int:
        """
        Returns the number of rooms.
        """
        return len(self._rooms)

    def add_room(self, room: Room) -> None:
        """
        Adds a room to the floor.
        """
        if room in self._rooms:
            raise ValueError("Room already exists.")

        self._rooms.append(room)

    def remove_room(self, room: Room) -> None:
        """
        Removes a room from the floor.
        """
        self._rooms.remove(room)

    def get_room(self, name: str) -> Room | None:
        """
        Returns a room by name.
        """
        for room in self._rooms:
            if room.name == name:
                return room

        return None

    def has_room(self, name: str) -> bool:
        """
        Checks whether a room exists.
        """
        return self.get_room(name) is not None

    def __str__(self) -> str:
        return (
            f"Floor(number={self.number}, "
            f"name='{self.name}', "
            f"rooms={self.room_count})"
        )