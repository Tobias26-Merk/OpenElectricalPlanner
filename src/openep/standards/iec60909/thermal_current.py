from __future__ import annotations

from math import sqrt


class ThermalCurrent:
    """
    IEC 60909 equivalent thermal short-circuit current.

    Calculates the equivalent thermal RMS current
    for a given fault duration.

    For the initial implementation the current is
    assumed to remain constant over the fault duration.
    """

    @staticmethod
    def calculate(
        ik: float,
        duration: float = 1.0,
    ) -> float:
        if duration <= 0.0:
            raise ValueError("duration must be greater than zero")

        return ik * sqrt(duration)