from __future__ import annotations

from dataclasses import dataclass
from math import atan2, degrees, hypot

from openep.foundation.base.value_object import ValueObject
from openep.foundation.units.length import Length


@dataclass(frozen=True, slots=True)
class Vector(ValueObject):
    """
    Immutable 2D vector.

    Components are represented as Length objects.
    """

    dx: Length
    dy: Length

    @classmethod
    def zero(cls) -> "Vector":
        """Returns the zero vector."""
        return cls(
            dx=Length.from_millimeters(0),
            dy=Length.from_millimeters(0),
        )

    @property
    def length(self) -> Length:
        """Returns the vector length."""
        return Length.from_millimeters(
            round(
                hypot(
                    self.dx.to_millimeters(),
                    self.dy.to_millimeters(),
                )
            )
        )

    @property
    def angle(self) -> float:
        """
        Returns the vector angle in degrees.
        0° points to the positive X-axis.
        """
        return degrees(
            atan2(
                self.dy.to_millimeters(),
                self.dx.to_millimeters(),
            )
        )

    def normalized(self) -> "Vector":
        """
        Returns the normalized vector.

        Raises:
            ValueError: if the vector has zero length.
        """
        length = self.length.to_millimeters()

        if length == 0:
            raise ValueError("Cannot normalize a zero vector.")

        return Vector(
            dx=Length.from_millimeters(
                round(self.dx.to_millimeters() / length * 1000)
            ),
            dy=Length.from_millimeters(
                round(self.dy.to_millimeters() / length * 1000)
            ),
        )

    def __add__(self, other: "Vector") -> "Vector":
        if not isinstance(other, Vector):
            return NotImplemented

        return Vector(
            dx=self.dx + other.dx,
            dy=self.dy + other.dy,
        )

    def __sub__(self, other: "Vector") -> "Vector":
        if not isinstance(other, Vector):
            return NotImplemented

        return Vector(
            dx=self.dx - other.dx,
            dy=self.dy - other.dy,
        )

    def __neg__(self) -> "Vector":
        return Vector(
            dx=Length.from_millimeters(-self.dx.to_millimeters()),
            dy=Length.from_millimeters(-self.dy.to_millimeters()),
        )

    def __str__(self) -> str:
        return (
            f"Vector("
            f"{self.dx.to_meters():.3f} m, "
            f"{self.dy.to_meters():.3f} m)"
        )

    def __repr__(self) -> str:
        return (
            f"Vector("
            f"dx={self.dx!r}, "
            f"dy={self.dy!r})"
        )