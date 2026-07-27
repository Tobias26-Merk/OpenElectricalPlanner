from __future__ import annotations

from dataclasses import dataclass

from openep.foundation.base.value_object import ValueObject


@dataclass(frozen=True)
class VoltageDrop(ValueObject):
    """
    Represents a voltage drop.

    Stores the absolute voltage drop (V) and
    the relative voltage drop (%).
    """

    volts: float

    percent: float

    def __post_init__(self) -> None:
        if self.volts < 0:
            raise ValueError(
                "Voltage drop must not be negative."
            )

        if self.percent < 0:
            raise ValueError(
                "Voltage drop percentage must not be negative."
            )

    def within_limit(self, maximum_percent: float) -> bool:
        return self.percent <= maximum_percent

    def __str__(self) -> str:
        return (
            f"{self.volts:.2f} V "
            f"({self.percent:.2f} %)"
        )