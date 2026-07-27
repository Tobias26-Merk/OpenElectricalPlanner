from __future__ import annotations

from dataclasses import dataclass

from openep.foundation.base.value_object import ValueObject


@dataclass(frozen=True)
class Length(ValueObject):
    """
    Immutable value object representing a length.
    """

    meters: float

    def __post_init__(self) -> None:
        if self.meters <= 0:
            raise ValueError("Length must be greater than zero.")

    @classmethod
    def from_meters(cls, meters: float) -> "Length":
        return cls(meters)

    def to_meters(self) -> float:
        return self.meters

    def __str__(self) -> str:
        return f"{self.meters:g} m"