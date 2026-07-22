from __future__ import annotations

from dataclasses import dataclass, field

from openep.domain.building.room import Room
from openep.foundation.base.entity import Entity
from openep.foundation.exceptions.building import (
    DuplicateRoomException,
    EmptyFloorNameException,
    RoomNotFoundException,
)
from openep.foundation.identifiers.entity_id import EntityId


@dataclass(eq=False)
class Floor(Entity):
    """
    Represents a building floor containing multiple rooms.
    """

    id: EntityId
    number: int
    name: str
    _rooms: list[Room] = field(default_factory=list)

    def __post_init__(self) -> None:
        if not self.name.strip():
            raise EmptyFloorNameException()

    @property
    def rooms(self) -> tuple[Room, ...]:
        return tuple(self._rooms)

    def add_room(self, room: Room) -> None:
        if self.has_room(room.name):
            raise DuplicateRoomException()

        self._rooms.append(room)

    def remove_room(self, name: str) -> None:
        room = self.get_room(name)
        self._rooms.remove(room)

    def get_room(self, name: str) -> Room:
        for room in self._rooms:
            if room.name == name:
                return room

        raise RoomNotFoundException()

    def has_room(self, name: str) -> bool:
        return any(room.name == name for room in self._rooms)