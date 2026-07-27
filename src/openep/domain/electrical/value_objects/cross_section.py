from __future__ import annotations

from dataclasses import dataclass

from openep.foundation.base.value_object import ValueObject


@dataclass(frozen=True)
class CrossSection(ValueObject):
    """
    Immutable value object representing a conductor cross-section.
    """

    square_millimeters: float

    def __post_init__(self) -> None:
        object.__setattr__(
            self,
            "square_millimeters",
            float(self.square_millimeters),
        )

        if self.square_millimeters <= 0:
            raise ValueError(
                "Cross-section must be greater than zero."
            )

    @classmethod
    def from_mm2(
        cls,
        square_millimeters: float,
    ) -> "CrossSection":
        return cls(square_millimeters)

    def to_mm2(self) -> float:
        return self.square_millimeters

    def __float__(self) -> float:
        return float(self.square_millimeters)

    def __str__(self) -> str:
        return f"{self.square_millimeters:g} mm²"