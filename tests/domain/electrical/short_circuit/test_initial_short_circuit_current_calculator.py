import math

import pytest

from openep.domain.electrical.short_circuit import (
    InitialShortCircuitCurrentCalculator,
    TheveninEquivalent,
)
from openep.domain.electrical.value_objects import (
    Impedance,
    Reactance,
    Resistance,
    VoltageFactor,
)


def test_initial_short_circuit_current():
    equivalent = TheveninEquivalent(
        impedance=Impedance(
            Resistance.from_ohms(0.10),
            Reactance.from_ohms(0.20),
        )
    )

    current = (
        InitialShortCircuitCurrentCalculator.calculate(
            nominal_voltage=400.0,
            equivalent=equivalent,
            voltage_factor=VoltageFactor(1.0),
        )
    )

    expected = 400.0 / (
        math.sqrt(3)
        * equivalent.impedance.magnitude
    )

    assert current == pytest.approx(expected)


def test_initial_short_circuit_current_with_voltage_factor():
    equivalent = TheveninEquivalent(
        impedance=Impedance(
            Resistance.from_ohms(0.10),
            Reactance.from_ohms(0.20),
        )
    )

    current = (
        InitialShortCircuitCurrentCalculator.calculate(
            nominal_voltage=400.0,
            equivalent=equivalent,
            voltage_factor=VoltageFactor(1.10),
        )
    )

    expected = (
        1.10
        * 400.0
        / (
            math.sqrt(3)
            * equivalent.impedance.magnitude
        )
    )

    assert current == pytest.approx(expected)