from __future__ import annotations

from math import exp


class KappaFactor:
    """
    IEC 60909 kappa factor.

    The kappa factor is used to calculate the peak
    short-circuit current from the initial symmetrical
    short-circuit current.

    Formula (IEC 60909):

        κ = 1.02 + 0.98 · e^(-3 · R/X)
    """

    @staticmethod
    def calculate(
        resistance: float,
        reactance: float,
    ) -> float:
        if reactance <= 0.0:
            return 2.0

        return 1.02 + 0.98 * exp(-3.0 * resistance / reactance)