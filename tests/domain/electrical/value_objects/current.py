from __future__ import annotations

from dataclasses import dataclass

from openep.foundation.base.value_object import ValueObject


@dataclass(frozen=True)
class Current(ValueObject):
    """
    Immutable value object representing an electrical current.
    """

    amperes: float

    def __post_init__(self) -> None:
        if self.amperes <= 0:
            raise ValueError("Current must be greater than zero.")

    @classmethod
    def from_amperes(cls, amperes: float) -> "Current":
        return cls(amperes)

    def to_amperes(self) -> float:
        return self.amperes

    def __str__(self) -> str:
        return f"{self.amperes:g} A"