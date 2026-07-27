from __future__ import annotations

import math

from openep.domain.electrical.value_objects import (
    KappaFactor,
    PeakShortCircuitCurrent,
)


class PeakShortCircuitCurrentCalculator:
    """
    Calculates the peak short-circuit current (ip)
    according to IEC 60909.

    Formula:
        ip = κ · √2 · Ik″
    """

    @staticmethod
    def calculate(
        initial_short_circuit_current: float,
        kappa_factor: KappaFactor,
    ) -> PeakShortCircuitCurrent:
        current = (
            float(kappa_factor)
            * math.sqrt(2.0)
            * initial_short_circuit_current
        )

        return PeakShortCircuitCurrent.from_amperes(
            current
        )