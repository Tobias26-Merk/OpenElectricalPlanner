import pytest

from openep.domain.electrical.short_circuit.equivalent_impedance_calculator import (
    EquivalentImpedanceCalculator,
)
from openep.domain.electrical.value_objects import (
    Impedance,
    Reactance,
    Resistance,
)


def test_single_impedance():
    z = Impedance(
        Resistance.from_ohms(0.10),
        Reactance.from_ohms(0.20),
    )

    result = EquivalentImpedanceCalculator.series([z])

    assert result == z


def test_two_series_impedances():
    z1 = Impedance(
        Resistance.from_ohms(0.10),
        Reactance.from_ohms(0.20),
    )

    z2 = Impedance(
        Resistance.from_ohms(0.05),
        Reactance.from_ohms(0.10),
    )

    result = EquivalentImpedanceCalculator.series([z1, z2])

    assert result.resistance.ohms == pytest.approx(0.15)
    assert result.reactance.ohms == pytest.approx(0.30)


def test_empty_series_returns_zero():
    result = EquivalentImpedanceCalculator.series([])

    assert result.resistance.ohms == pytest.approx(0.0)
    assert result.reactance.ohms == pytest.approx(0.0)