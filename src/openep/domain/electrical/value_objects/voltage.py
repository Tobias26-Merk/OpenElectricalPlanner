from __future__ import annotations

from dataclasses import dataclass

from openep.foundation.base.value_object import ValueObject


@dataclass(frozen=True)
class Voltage(ValueObject):
    """
    Immutable value object representing an electrical voltage.
    """

    volts: float

    def __post_init__(self) -> None:
        if self.volts <= 0:
            raise ValueError("Voltage must be greater than zero.")

    @classmethod
    def from_volts(cls, volts: float) -> "Voltage":
        return cls(volts)

    def to_volts(self) -> float:
        return self.volts

    def __str__(self) -> str:
        return f"{self.volts:g} V"