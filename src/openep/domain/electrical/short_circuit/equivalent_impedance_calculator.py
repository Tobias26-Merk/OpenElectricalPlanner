from __future__ import annotations

from openep.domain.electrical.value_objects import (
    Impedance,
    Resistance,
    Reactance,
)


class EquivalentImpedanceCalculator:
    """
    Calculates equivalent impedances.
    """

    @staticmethod
    def series(impedances: list[Impedance]) -> Impedance:
        resistance = Resistance.from_ohms(0.0)
        reactance = Reactance.from_ohms(0.0)

        for impedance in impedances:
            resistance += impedance.resistance
            reactance += impedance.reactance

        return Impedance(
            resistance=resistance,
            reactance=reactance,
        )