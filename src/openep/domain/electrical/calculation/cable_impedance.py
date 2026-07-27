from __future__ import annotations

from dataclasses import dataclass

from openep.foundation.base.value_object import ValueObject


@dataclass(frozen=True, slots=True)
class CableImpedance(ValueObject):
    """
    Cable impedance in Ohm.

    Currently only the resistive component is available.
    Future versions will add the inductive reactance.
    """

    resistance: float
    reactance: float = 0.0

    def __post_init__(self) -> None:
        if self.resistance < 0:
            raise ValueError(
                "Resistance must be >= 0."
            )

        if self.reactance < 0:
            raise ValueError(
                "Reactance must be >= 0."
            )

    @property
    def impedance(self) -> float:
        """
        Magnitude of the impedance.
        """

        return (
            self.resistance**2
            + self.reactance**2
        ) ** 0.5

    def __float__(self) -> float:
        return self.impedance

    def __str__(self) -> str:
        return (
            f"{self.impedance:.4f} Ω "
            f"(R={self.resistance:.4f} Ω, "
            f"X={self.reactance:.4f} Ω)"
        )