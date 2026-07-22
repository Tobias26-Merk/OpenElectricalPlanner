from __future__ import annotations

from dataclasses import dataclass

from openep.foundation.base.entity import Entity
from openep.foundation.geometry.two_d.boundary import Boundary
from openep.foundation.geometry.two_d.point import Point
from openep.foundation.identifiers.entity_id import EntityId
from openep.foundation.units.area import Area
from openep.foundation.units.length import Length


@dataclass(eq=False)
class Room(Entity):
    """
    Represents a room within a floor.
    """

    id: EntityId
    name: str
    boundary: Boundary

    def __post_init__(self) -> None:
        if not self.name.strip():
            raise ValueError("Room name must not be empty.")

    @property
    def area(self) -> Area:
        """
        Returns the room area.
        """
        return self.boundary.area

    @property
    def center(self) -> Point:
        """
        Returns the room center.
        """
        return self.boundary.center

    @property
    def width(self) -> Length:
        """
        Returns the room width.
        """
        return self.boundary.width

    @property
    def height(self) -> Length:
        """
        Returns the room height.
        """
        return self.boundary.height

    def contains(self, point: Point) -> bool:
        """
        Returns True if the point is inside the room.
        """
        return self.boundary.contains(point)

    def __str__(self) -> str:
        return (
            f"Room("
            f"name='{self.name}', "
            f"area={self.area.to_square_meters()} m²)"
        )