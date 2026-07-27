import pytest

from openep.standards.iec60909 import ThermalCurrent


def test_default_duration():
    assert ThermalCurrent.calculate(10000.0) == 10000.0


def test_two_second_duration():
    assert ThermalCurrent.calculate(10000.0, 4.0) == 20000.0


def test_invalid_duration():
    with pytest.raises(ValueError):
        ThermalCurrent.calculate(10000.0, 0.0)