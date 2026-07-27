import math

import pytest

from openep.domain.electrical.short_circuit import (
    PeakShortCircuitCurrentCalculator,
)
from openep.domain.electrical.value_objects import (
    KappaFactor,
    PeakShortCircuitCurrent,
)


def test_peak_short_circuit_current():
    current = PeakShortCircuitCurrentCalculator.calculate(
        initial_short_circuit_current=10000.0,
        kappa_factor=KappaFactor(1.8),
    )

    expected = (
        1.8
        * math.sqrt(2.0)
        * 10000.0
    )

    assert isinstance(
        current,
        PeakShortCircuitCurrent,
    )

    assert current.to_amperes() == pytest.approx(
        expected
    )