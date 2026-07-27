from __future__ import annotations

import math

from openep.domain.electrical.short_circuit.thevenin_equivalent import (
    TheveninEquivalent,
)
from openep.domain.electrical.value_objects import (
    VoltageFactor,
)


class InitialShortCircuitCurrentCalculator:
    """
    Calculates the initial symmetrical short-circuit current (Ik″)
    according to IEC 60909.
    """

    @staticmethod
    def calculate(
        nominal_voltage: float,
        equivalent: TheveninEquivalent,
        voltage_factor: VoltageFactor = VoltageFactor(1.0),
    ) -> float:
        return (
            float(voltage_factor)
            * nominal_voltage
            / (
                math.sqrt(3.0)
                * equivalent.impedance.magnitude
            )
        )