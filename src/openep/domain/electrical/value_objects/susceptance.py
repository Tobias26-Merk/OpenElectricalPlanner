from __future__ import annotations

from dataclasses import dataclass

from openep.foundation.base.value_object import ValueObject


@dataclass(frozen=True, slots=True)
class Susceptance(ValueObject):
    """
    Electrical susceptance in Siemens (S).
    """

    siemens: float

    def __post_init__(self) -> None:
        if self.siemens < 0:
            raise ValueError(
                "Susceptance must be >= 0."
            )

    def __add__(
        self,
        other: "Susceptance",
    ) -> "Susceptance":
        return Susceptance(
            self.siemens + other.siemens
        )

    def __sub__(
        self,
        other: "Susceptance",
    ) -> "Susceptance":
        value = (
            self.siemens
            - other.siemens
        )

        if value < 0:
            raise ValueError(
                "Susceptance must be >= 0."
            )

        return Susceptance(value)

    def __mul__(
        self,
        factor: float,
    ) -> "Susceptance":
        return Susceptance(
            self.siemens * factor
        )

    __rmul__ = __mul__

    def __truediv__(
        self,
        divisor: float,
    ) -> "Susceptance":
        if divisor == 0:
            raise ZeroDivisionError

        return Susceptance(
            self.siemens / divisor
        )

    def __str__(self) -> str:
        return f"{self.siemens:g} S"