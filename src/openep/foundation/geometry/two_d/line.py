from __future__ import annotations

from dataclasses import dataclass

from openep.foundation.base.value_object import ValueObject
from openep.foundation.geometry.two_d.direction import Direction
from openep.foundation.geometry.two_d.point import Point
from openep.foundation.units.length import Length


@dataclass(frozen=True, slots=True)
class Line(ValueObject):
    """
    Immutable 2D line segment defined by two points.
    """

    start: Point
    end: Point

    @property
    def length(self) -> Length:
        """
        Returns the line length.
        """
        return self.start.distance_to(self.end)

    @property
    def direction(self) -> Direction:
        """
        Returns the direction from start to end.
        """
        vector = self.start.vector_to(self.end)

        return Direction.from_components(
            vector.dx.to_millimeters(),
            vector.dy.to_millimeters(),
        )

    @property
    def midpoint(self) -> Point:
        """
        Returns the midpoint of the line.
        """
        x = (
            self.start.x.to_millimeters()
            + self.end.x.to_millimeters()
        ) // 2

        y = (
            self.start.y.to_millimeters()
            + self.end.y.to_millimeters()
        ) // 2

        return Point(
            x=Length.from_millimeters(x),
            y=Length.from_millimeters(y),
        )

    def __str__(self) -> str:
        return f"Line({self.start} -> {self.end})"