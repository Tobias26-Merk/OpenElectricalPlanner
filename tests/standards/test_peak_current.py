from math import sqrt

from openep.standards.iec60909 import (
    KappaFactor,
    PeakCurrent,
)


def test_peak_current_uses_kappa():
    ik = 10_000.0
    r = 0.1
    x = 0.4

    expected = (
        KappaFactor.calculate(r, x)
        * sqrt(2.0)
        * ik
    )

    assert PeakCurrent.calculate(
        ik,
        r,
        x,
    ) == expected