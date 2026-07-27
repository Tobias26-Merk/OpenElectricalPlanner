from __future__ import annotations

from dataclasses import dataclass

from openep.domain.electrical.value_objects.conductance import (
    Conductance,
)
from openep.domain.electrical.value_objects.susceptance import (
    Susceptance,
)
from openep.foundation.base.value_object import ValueObject


@dataclass(frozen=True, slots=True)
class Admittance(ValueObject):
    """
    Electrical admittance.

    Y = G + jB
    """

    conductance: Conductance
    susceptance: Susceptance = Susceptance(0.0)

    @property
    def magnitude(self) -> float:
        return (
            self.conductance.siemens ** 2
            + self.susceptance.siemens ** 2
        ) ** 0.5

    def __add__(
        self,
        other: "Admittance",
    ) -> "Admittance":
        return Admittance(
            conductance=Conductance(
                self.conductance.siemens
                + other.conductance.siemens
            ),
            susceptance=Susceptance(
                self.susceptance.siemens
                + other.susceptance.siemens
            ),
        )

    def __str__(self) -> str:
        return (
            f"{self.conductance.siemens:g} S + "
            f"j{self.susceptance.siemens:g} S"
        )