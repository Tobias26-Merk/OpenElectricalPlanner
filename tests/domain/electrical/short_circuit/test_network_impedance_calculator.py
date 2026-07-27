import pytest

from openep.domain.electrical.short_circuit.network_impedance_calculator import (
    NetworkImpedanceCalculator,
)
from openep.domain.electrical.value_objects import (
    Impedance,
    Reactance,
    Resistance,
)


def test_empty_path_returns_zero():
    result = NetworkImpedanceCalculator.calculate([])

    assert result.resistance.ohms == pytest.approx(0.0)
    assert result.reactance.ohms == pytest.approx(0.0)


def test_single_impedance():
    impedance = Impedance(
        Resistance.from_ohms(0.10),
        Reactance.from_ohms(0.20),
    )

    result = NetworkImpedanceCalculator.calculate([impedance])

    assert result == impedance


def test_multiple_impedances():
    impedances = [
        Impedance(
            Resistance.from_ohms(0.10),
            Reactance.from_ohms(0.20),
        ),
        Impedance(
            Resistance.from_ohms(0.05),
            Reactance.from_ohms(0.10),
        ),
    ]

    result = NetworkImpedanceCalculator.calculate(impedances)

    assert result.resistance.ohms == pytest.approx(0.15)
    assert result.reactance.ohms == pytest.approx(0.30)