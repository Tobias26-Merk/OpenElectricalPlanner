from __future__ import annotations

from dataclasses import dataclass

from openep.foundation.base.value_object import ValueObject


@dataclass(frozen=True)
class Resistance(ValueObject):
    """
    Immutable value object representing an electrical resistance.
    """

    ohms: float

    def __post_init__(self) -> None:
        if self.ohms < 0:
            raise ValueError("Resistance cannot be negative.")

    @classmethod
    def from_ohms(cls, ohms: float) -> "Resistance":
        return cls(ohms)

    def to_ohms(self) -> float:
        return self.ohms

    def __add__(self, other: "Resistance") -> "Resistance":
        if not isinstance(other, Resistance):
            return NotImplemented
        return Resistance(self.ohms + other.ohms)

    def __sub__(self, other: "Resistance") -> "Resistance":
        if not isinstance(other, Resistance):
            return NotImplemented
        return Resistance(self.ohms - other.ohms)

    def __mul__(self, factor: float) -> "Resistance":
        return Resistance(self.ohms * factor)

    def __truediv__(self, divisor: float) -> "Resistance":
        if divisor == 0:
            raise ZeroDivisionError("Division by zero.")
        return Resistance(self.ohms / divisor)

    def __str__(self) -> str:
        return f"{self.ohms:g} Ω"