import math

import pytest

from openep.domain.electrical.source import UtilitySource


def test_source_impedance():
    source = UtilitySource(
        nominal_voltage_value=400.0,
        prospective_short_circuit_current=10000.0,
    )

    expected = 400 / (
        math.sqrt(3) * 10000
    )

    assert source.source_impedance == pytest.approx(expected)


def test_short_circuit_current():
    source = UtilitySource(
        nominal_voltage_value=400.0,
        prospective_short_circuit_current=10000.0,
    )

    assert source.short_circuit_current == pytest.approx(
        10000.0
    )


def test_invalid_short_circuit_current():
    with pytest.raises(ValueError):
        UtilitySource(
            nominal_voltage_value=400.0,
            prospective_short_circuit_current=0.0,
        ).source_impedance