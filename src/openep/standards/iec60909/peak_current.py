from __future__ import annotations

from math import sqrt

from .kappa_factor import KappaFactor


class PeakCurrent:
    """
    IEC 60909 peak short-circuit current.
    """

    @classmethod
    def calculate(
        cls,
        ik: float,
        resistance: float,
        reactance: float,
    ) -> float:
        kappa = KappaFactor.calculate(
            resistance=resistance,
            reactance=reactance,
        )

        return kappa * sqrt(2.0) * ik