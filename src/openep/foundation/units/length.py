from __future__ import annotations

from dataclasses import dataclass

from openep.foundation.base.value_object import ValueObject
from openep.foundation.units.area import Area


@dataclass(frozen=True, slots=True)
class Length(ValueObject):
    """
    Immutable length value.

    Internally stored in millimeters.
    """

    millimeters: int

    @classmethod
    def from_meters(cls, value: float) -> "Length":
        return cls(round(value * 1000))

    @classmethod
    def from_centimeters(cls, value: float) -> "Length":
        return cls(round(value * 10))

    @classmethod
    def from_millimeters(cls, value: int) -> "Length":
        return cls(value)

    def to_meters(self) -> float:
        return self.millimeters / 1000

    def to_centimeters(self) -> float:
        return self.millimeters / 10

    def to_millimeters(self) -> int:
        return self.millimeters

    def __add__(self, other: "Length") -> "Length":
        if not isinstance(other, Length):
            return NotImplemented
        return Length(self.millimeters + other.millimeters)

    def __sub__(self, other: "Length") -> "Length":
        if not isinstance(other, Length):
            return NotImplemented
        return Length(self.millimeters - other.millimeters)

    def __mul__(self, other: "Length") -> Area:
        if not isinstance(other, Length):
            return NotImplemented
        return Area.from_square_millimeters(
            self.millimeters * other.millimeters
        )

    def __str__(self) -> str:
        return f"{self.to_meters():.3f} m"

    def __repr__(self) -> str:
        return f"Length({self.millimeters} mm)"