import pytest

from openep.domain.electrical.value_objects import VoltageFactor


def test_create_voltage_factor():
    factor = VoltageFactor(1.10)

    assert factor.value == pytest.approx(1.10)


def test_voltage_factor_float():
    factor = VoltageFactor(1.05)

    assert float(factor) == pytest.approx(1.05)


def test_voltage_factor_rejects_zero():
    with pytest.raises(ValueError):
        VoltageFactor(0.0)


def test_voltage_factor_rejects_negative():
    with pytest.raises(ValueError):
        VoltageFactor(-1.0)