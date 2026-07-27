from __future__ import annotations

from dataclasses import dataclass

from openep.foundation.base.value_object import ValueObject


@dataclass(frozen=True, slots=True)
class Percentage(ValueObject):
    """
    Immutable percentage value object.
    """

    value: float

    def __post_init__(self) -> None:
        object.__setattr__(self, "value", float(self.value))

        if self.value < 0:
            raise ValueError(
                "Percentage must not be negative."
            )

    @property
    def percent(self) -> float:
        return self.value

    def as_fraction(self) -> float:
        return self.value / 100.0

    def __float__(self) -> float:
        return self.value

    def __str__(self) -> str:
        return f"{self.value:g} %"