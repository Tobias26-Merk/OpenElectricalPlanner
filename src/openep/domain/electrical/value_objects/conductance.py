from __future__ import annotations

from dataclasses import dataclass

from openep.foundation.base.value_object import ValueObject


@dataclass(frozen=True, slots=True)
class Conductance(ValueObject):
    """
    Electrical conductance in Siemens (S).
    """

    siemens: float

    def __post_init__(self) -> None:
        if self.siemens < 0:
            raise ValueError(
                "Conductance must be >= 0."
            )

    def __add__(
        self,
        other: "Conductance",
    ) -> "Conductance":
        return Conductance(
            self.siemens + other.siemens
        )

    def __sub__(
        self,
        other: "Conductance",
    ) -> "Conductance":
        value = (
            self.siemens
            - other.siemens
        )

        if value < 0:
            raise ValueError(
                "Conductance must be >= 0."
            )

        return Conductance(value)

    def __mul__(
        self,
        factor: float,
    ) -> "Conductance":
        return Conductance(
            self.siemens * factor
        )

    __rmul__ = __mul__

    def __truediv__(
        self,
        divisor: float,
    ) -> "Conductance":
        if divisor == 0:
            raise ZeroDivisionError

        return Conductance(
            self.siemens / divisor
        )

    def __str__(self) -> str:
        return f"{self.siemens:g} S"