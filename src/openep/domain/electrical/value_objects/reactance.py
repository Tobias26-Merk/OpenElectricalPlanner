from __future__ import annotations

from dataclasses import dataclass

from openep.foundation.base.value_object import ValueObject


@dataclass(frozen=True)
class Reactance(ValueObject):
    """
    Immutable value object representing an electrical reactance.
    """

    ohms: float

    def __post_init__(self) -> None:
        if self.ohms < 0:
            raise ValueError("Reactance cannot be negative.")

    @classmethod
    def from_ohms(cls, ohms: float) -> "Reactance":
        return cls(ohms)

    def to_ohms(self) -> float:
        return self.ohms

    def __add__(self, other: "Reactance") -> "Reactance":
        if not isinstance(other, Reactance):
            return NotImplemented
        return Reactance(self.ohms + other.ohms)

    def __sub__(self, other: "Reactance") -> "Reactance":
        if not isinstance(other, Reactance):
            return NotImplemented
        return Reactance(self.ohms - other.ohms)

    def __mul__(self, factor: float) -> "Reactance":
        return Reactance(self.ohms * factor)

    def __truediv__(self, divisor: float) -> "Reactance":
        if divisor == 0:
            raise ZeroDivisionError("Division by zero.")
        return Reactance(self.ohms / divisor)

    def __str__(self) -> str:
        return f"{self.ohms:g} Ω"