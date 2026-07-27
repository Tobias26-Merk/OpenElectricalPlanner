from __future__ import annotations

import math

from openep.domain.electrical.value_objects import (
    KappaFactor,
)


class KappaFactorCalculator:
    """
    Calculates the IEC 60909 kappa factor.

    The current implementation uses the commonly applied
    approximation for radial networks based on the X/R ratio.

    Future revisions may extend this implementation for
    meshed networks and additional IEC 60909 correction
    methods.
    """

    @staticmethod
    def calculate(
        *,
        x_over_r_ratio: float,
    ) -> KappaFactor:
        if x_over_r_ratio <= 0.0:
            raise ValueError(
                "X/R ratio must be greater than zero."
            )

        kappa = (
            1.02
            + 0.98
            * math.exp(
                -3.0 / x_over_r_ratio
            )
        )

        return KappaFactor(kappa)