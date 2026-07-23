import pytest

from openep.domain.electrical.value_objects import Voltage


def test_create_voltage():
    voltage = Voltage.from_volts(230)

    assert voltage.to_volts() == pytest.approx(230)


def test_create_three_phase_voltage():
    voltage = Voltage.from_volts(400)

    assert voltage.to_volts() == pytest.approx(400)


def test_voltage_is_immutable():
    voltage = Voltage.from_volts(230)

    with pytest.raises(AttributeError):
        voltage.volts = 400


def test_negative_voltage():
    with pytest.raises(ValueError):
        Voltage.from_volts(-1)


def test_zero_voltage():
    with pytest.raises(ValueError):
        Voltage.from_volts(0)


def test_voltage_string():
    voltage = Voltage.from_volts(230)

    assert str(voltage) == "230 V"