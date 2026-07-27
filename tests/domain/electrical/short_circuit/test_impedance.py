import math

import pytest

from openep.domain.electrical.short_circuit import Impedance


def test_impedance_magnitude():
    impedance = Impedance(
        resistance=0.3,
        reactance=0.4,
    )

    assert impedance.magnitude == pytest.approx(0.5)


def test_impedance_addition():
    z1 = Impedance(
        resistance=0.1,
        reactance=0.2,
    )

    z2 = Impedance(
        resistance=0.4,
        reactance=0.3,
    )

    total = z1 + z2

    assert total.resistance == pytest.approx(0.5)
    assert total.reactance == pytest.approx(0.5)