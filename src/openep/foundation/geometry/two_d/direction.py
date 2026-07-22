from __future__ import annotations

from dataclasses import dataclass
from math import atan2, cos, degrees, radians, sin

from openep.foundation.base.value_object import ValueObject


@dataclass(frozen=True, slots=True)
class Direction(ValueObject):
    """
    Represents a direction in 2D.

    Internally stored as an angle in degrees.
    """

    angle: float

    @classmethod
    def east(cls) -> "Direction":
        return cls(0.0)

    @classmethod
    def north(cls) -> "Direction":
        return cls(90.0)

    @classmethod
    def west(cls) -> "Direction":
        return cls(180.0)

    @classmethod
    def south(cls) -> "Direction":
        return cls(270.0)

    @classmethod
    def from_components(cls, x: float, y: float) -> "Direction":
        return cls(degrees(atan2(y, x)))

    @property
    def x(self) -> float:
        return cos(radians(self.angle))

    @property
    def y(self) -> float:
        return sin(radians(self.angle))

    def __str__(self) -> str:
        return f"{self.angle:.2f}°"