from __future__ import annotations

from dataclasses import dataclass

from openep.domain.electrical.value_objects.reactance import Reactance
from openep.domain.electrical.value_objects.resistance import Resistance
from openep.foundation.base.value_object import ValueObject


@dataclass(frozen=True, slots=True)
class Impedance(ValueObject):
    """
    Immutable electrical impedance value object.

    Resistance and reactance are represented as dedicated
    value objects and expressed in Ohm.
    """

    resistance: Resistance
    reactance: Reactance = Reactance(0.0)

    @property
    def magnitude(self) -> float:
        return (
            self.resistance.ohms ** 2
            + self.reactance.ohms ** 2
        ) ** 0.5

    @property
    def ohms(self) -> float:
        """
        Returns the magnitude of the impedance in Ohm.
        """

        return self.magnitude

    def to_ohms(self) -> float:
        """
        Returns the magnitude of the impedance in Ohm.
        """

        return self.magnitude

    def __add__(
        self,
        other: "Impedance",
    ) -> "Impedance":
        return Impedance(
            resistance=Resistance(
                self.resistance.ohms
                + other.resistance.ohms
            ),
            reactance=Reactance(
                self.reactance.ohms
                + other.reactance.ohms
            ),
        )

    def parallel(
        self,
        other: "Impedance",
    ) -> "Impedance":
        """
        Parallel connection of two impedances.
        """

        z1 = complex(
            self.resistance.ohms,
            self.reactance.ohms,
        )

        z2 = complex(
            other.resistance.ohms,
            other.reactance.ohms,
        )

        if z1 == 0 or z2 == 0:
            raise ValueError(
                "Impedance must be greater than zero."
            )

        zp = (z1 * z2) / (z1 + z2)

        return Impedance(
            resistance=Resistance(zp.real),
            reactance=Reactance(zp.imag),
        )

    def __str__(self) -> str:
        return (
            f"{self.resistance.ohms:g} Ω + "
            f"j{self.reactance.ohms:g} Ω"
        )