from __future__ import annotations

from dataclasses import dataclass

from openep.foundation.base.value_object import ValueObject


@dataclass(frozen=True)
class Frequency(ValueObject):
    """
    Immutable value object representing an electrical frequency.
    """

    hertz: float

    def __post_init__(self) -> None:
        if self.hertz <= 0:
            raise ValueError("Frequency must be greater than zero.")

    @classmethod
    def from_hertz(cls, hertz: float) -> "Frequency":
        return cls(hertz)

    def to_hertz(self) -> float:
        return self.hertz

    def __str__(self) -> str:
        return f"{self.hertz:g} Hz"