from __future__ import annotations

from dataclasses import dataclass

from openep.foundation.base.value_object import ValueObject


@dataclass(frozen=True, slots=True)
class Impedance(ValueObject):
    """
    Electrical impedance.

    Values are given in Ohm.
    """

    resistance: float
    reactance: float = 0.0

    @property
    def magnitude(self) -> float:
        return (
            self.resistance ** 2
            + self.reactance ** 2
        ) ** 0.5

    def __add__(
        self,
        other: "Impedance",
    ) -> "Impedance":
        return Impedance(
            resistance=self.resistance + other.resistance,
            reactance=self.reactance + other.reactance,
        )

    def parallel(
        self,
        other: "Impedance",
    ) -> "Impedance":
        """
        Parallel connection of two impedances.

        The calculation is performed using complex
        impedance arithmetic.
        """

        z1 = complex(
            self.resistance,
            self.reactance,
        )

        z2 = complex(
            other.resistance,
            other.reactance,
        )

        if z1 == 0 or z2 == 0:
            raise ValueError(
                "Impedance must be greater than zero."
            )

        zp = (z1 * z2) / (z1 + z2)

        return Impedance(
            resistance=zp.real,
            reactance=zp.imag,
        )