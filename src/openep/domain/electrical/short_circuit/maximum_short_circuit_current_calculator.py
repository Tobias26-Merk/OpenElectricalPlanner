from __future__ import annotations

from openep.domain.electrical.short_circuit.initial_short_circuit_current_calculator import (
    InitialShortCircuitCurrentCalculator,
)
from openep.domain.electrical.short_circuit.thevenin_equivalent import (
    TheveninEquivalent,
)
from openep.domain.electrical.value_objects import VoltageFactor


class MaximumShortCircuitCurrentCalculator:
    """
    Calculates the maximum initial symmetrical short-circuit
    current (Ik″ max) according to IEC 60909.
    """

    @staticmethod
    def calculate(
        nominal_voltage: float,
        equivalent: TheveninEquivalent,
    ) -> float:
        return InitialShortCircuitCurrentCalculator.calculate(
            nominal_voltage=nominal_voltage,
            equivalent=equivalent,
            voltage_factor=VoltageFactor(1.10),
        )