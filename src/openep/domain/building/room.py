from __future__ import annotations

from dataclasses import dataclass

from openep.foundation.base.entity import Entity
from openep.foundation.exceptions.building import (
    EmptyRoomNameException,
)
from openep.foundation.geometry.two_d.boundary import Boundary
from openep.foundation.geometry.two_d.point import Point
from openep.foundation.identifiers.entity_id import EntityId
from openep.foundation.units.area import Area
from openep.foundation.units.length import Length


@dataclass(eq=False)
class Room(Entity):
    """
    Represents a room inside a building.
    """

    id: EntityId
    name: str
    boundary: Boundary

    def __post_init__(self) -> None:
        if not self.name.strip():
            raise EmptyRoomNameException()

    @property
    def area(self) -> Area:
        return self.boundary.area

    @property
    def width(self) -> Length:
        return self.boundary.width

    @property
    def height(self) -> Length:
        return self.boundary.height

    @property
    def center(self) -> Point:
        return self.boundary.center

    def contains(self, point: Point) -> bool:
        return self.boundary.contains(point)