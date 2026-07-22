from __future__ import annotations

from dataclasses import dataclass
from math import hypot

from openep.foundation.base.value_object import ValueObject
from openep.foundation.geometry.two_d.vector import Vector
from openep.foundation.units.length import Length


@dataclass(frozen=True, slots=True)
class Point(ValueObject):
    """
    Immutable 2D point.

    Coordinates are represented as Length objects.
    """

    x: Length
    y: Length

    @classmethod
    def origin(cls) -> "Point":
        """Returns the origin (0, 0)."""
        return cls(
            x=Length.from_millimeters(0),
            y=Length.from_millimeters(0),
        )

    def translate(self, dx: Length, dy: Length) -> "Point":
        """
        Returns a new translated point.
        """
        return Point(
            x=self.x + dx,
            y=self.y + dy,
        )

    def move(self, vector: Vector) -> "Point":
        """
        Returns a new point translated by a vector.
        """
        return Point(
            x=self.x + vector.dx,
            y=self.y + vector.dy,
        )

    def vector_to(self, other: "Point") -> Vector:
        """
        Returns the vector from this point to another point.
        """
        return Vector(
            dx=other.x - self.x,
            dy=other.y - self.y,
        )

    def distance_to(self, other: "Point") -> Length:
        """
        Returns the Euclidean distance to another point.
        """
        dx = other.x.to_millimeters() - self.x.to_millimeters()
        dy = other.y.to_millimeters() - self.y.to_millimeters()

        return Length.from_millimeters(
            round(hypot(dx, dy))
        )

    def __str__(self) -> str:
        return (
            f"Point("
            f"{self.x.to_meters():.3f} m, "
            f"{self.y.to_meters():.3f} m)"
        )

    def __repr__(self) -> str:
        return (
            f"Point("
            f"x={self.x!r}, "
            f"y={self.y!r})"
        )