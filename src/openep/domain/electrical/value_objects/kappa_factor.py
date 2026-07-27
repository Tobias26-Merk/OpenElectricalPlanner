from __future__ import annotations

from dataclasses import dataclass

from openep.foundation.base.value_object import ValueObject


@dataclass(frozen=True, slots=True)
class KappaFactor(ValueObject):
    value: float

    def __post_init__(self) -> None:
        if self.value <= 0.0:
            raise ValueError(
                "Kappa factor must be greater than zero."
            )

    def __float__(self) -> float:
        return self.value

    def __str__(self) -> str:
        return f"{self.value:g}"