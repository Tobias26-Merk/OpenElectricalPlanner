from __future__ import annotations

from dataclasses import dataclass

from openep.foundation.base.value_object import ValueObject


@dataclass(frozen=True, slots=True)
class Area(ValueObject):
    """
    Immutable area value.

    Internally stored in square millimeters.
    """

    square_millimeters: int

    @classmethod
    def from_square_meters(cls, value: float) -> "Area":
        return cls(round(value * 1_000_000))

    @classmethod
    def from_square_centimeters(cls, value: float) -> "Area":
        return cls(round(value * 100))

    @classmethod
    def from_square_millimeters(cls, value: int) -> "Area":
        return cls(value)

    def to_square_meters(self) -> float:
        return self.square_millimeters / 1_000_000

    def to_square_centimeters(self) -> float:
        return self.square_millimeters / 100

    def to_square_millimeters(self) -> int:
        return self.square_millimeters

    def __add__(self, other: "Area") -> "Area":
        return Area(self.square_millimeters + other.square_millimeters)

    def __sub__(self, other: "Area") -> "Area":
        return Area(self.square_millimeters - other.square_millimeters)