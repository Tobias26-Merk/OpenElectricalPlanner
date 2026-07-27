import math

import pytest

from openep.domain.electrical.short_circuit import (
    MinimumShortCircuitCurrentCalculator,
    TheveninEquivalent,
)
from openep.domain.electrical.value_objects import (
    Impedance,
    Reactance,
    Resistance,
)


def test_minimum_short_circuit_current():
    equivalent = TheveninEquivalent(
        impedance=Impedance(
            Resistance.from_ohms(0.10),
            Reactance.from_ohms(0.20),
        )
    )

    current = MinimumShortCircuitCurrentCalculator.calculate(
        nominal_voltage=400.0,
        equivalent=equivalent,
    )

    expected = (
        0.95
        * 400.0
        / (
            math.sqrt(3.0)
            * equivalent.impedance.magnitude
        )
    )

    assert current == pytest.approx(expected)