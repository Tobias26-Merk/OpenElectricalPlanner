from __future__ import annotations

from dataclasses import dataclass

from openep.foundation.base.value_object import ValueObject


@dataclass(frozen=True, slots=True)
class PeakShortCircuitCurrent(ValueObject):
    amperes: float

    def __post_init__(self) -> None:
        if self.amperes < 0.0:
            raise ValueError(
                "Peak short-circuit current cannot be negative."
            )

    @classmethod
    def from_amperes(
        cls,
        amperes: float,
    ) -> "PeakShortCircuitCurrent":
        return cls(amperes)

    def to_amperes(self) -> float:
        return self.amperes

    def __float__(self) -> float:
        return self.amperes

    def __str__(self) -> str:
        return f"{self.amperes:g} A"