from __future__ import annotations

from dataclasses import dataclass
from math import acos, cos, degrees, radians, sin, tan

from openep.foundation.base.value_object import ValueObject


@dataclass(frozen=True, slots=True)
class PhaseAngle(ValueObject):
    """
    Electrical phase angle.

    The value is stored in degrees.
    """

    degrees: float

    @property
    def radians(self) -> float:
        return radians(self.degrees)

    @property
    def sin(self) -> float:
        return sin(self.radians)

    @property
    def cos(self) -> float:
        return cos(self.radians)

    @property
    def tan(self) -> float:
        return tan(self.radians)

    @staticmethod
    def from_power_factor(
        power_factor: float,
    ) -> "PhaseAngle":
        """
        Creates a phase angle from the power factor.
        """

        if not 0.0 <= power_factor <= 1.0:
            raise ValueError(
                "Power factor must be between 0 and 1."
            )

        return PhaseAngle(
            degrees(acos(power_factor))
        )

    def __add__(
        self,
        other: "PhaseAngle",
    ) -> "PhaseAngle":
        return PhaseAngle(
            self.degrees + other.degrees
        )

    def __sub__(
        self,
        other: "PhaseAngle",
    ) -> "PhaseAngle":
        return PhaseAngle(
            self.degrees - other.degrees
        )

    def __str__(self) -> str:
        return f"{self.degrees:g}°"