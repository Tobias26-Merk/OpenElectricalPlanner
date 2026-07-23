from __future__ import annotations

from dataclasses import dataclass

from openep.foundation.base.value_object import ValueObject


@dataclass(frozen=True)
class Power(ValueObject):
    """
    Electrical active power in watts.
    """

    watts: float

    def __post_init__(self) -> None:
        if self.watts < 0:
            raise ValueError("Power cannot be negative.")

    @classmethod
    def from_watts(cls, watts: float) -> "Power":
        return cls(watts)

    @classmethod
    def from_kw(cls, kw: float) -> "Power":
        return cls(kw * 1000)

    @property
    def kw(self) -> float:
        return self.watts / 1000

    def __str__(self) -> str:
        if self.watts >= 1000:
            return f"{self.kw:g} kW"
        return f"{self.watts:g} W"