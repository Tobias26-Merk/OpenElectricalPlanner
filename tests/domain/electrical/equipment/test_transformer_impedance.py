import pytest

from openep.domain.electrical.equipment.transformer import Transformer
from openep.domain.electrical.value_objects import (
    ApparentPower,
    Impedance,
    Voltage,
)
from openep.foundation.value_objects.percentage import Percentage


def test_short_circuit_impedance_returns_impedance():
    transformer = Transformer(
        name="TR1",
        primary_voltage=Voltage.from_volts(20000),
        secondary_voltage=Voltage.from_volts(400),
        rated_power=ApparentPower.from_kva(630),
        uk_percent=Percentage(6),
    )

    impedance = transformer.short_circuit_impedance()

    assert isinstance(impedance, Impedance)


def test_short_circuit_impedance_value():
    transformer = Transformer(
        name="TR1",
        primary_voltage=Voltage.from_volts(20000),
        secondary_voltage=Voltage.from_volts(400),
        rated_power=ApparentPower.from_kva(630),
        uk_percent=Percentage(6),
    )

    impedance = transformer.short_circuit_impedance()

    expected = (
        (6.0 / 100.0)
        * (400.0 ** 2)
        / (630.0 * 1000.0)
    )

    assert impedance.resistance.ohms == pytest.approx(expected)
    assert impedance.reactance.ohms == pytest.approx(0.0)


def test_short_circuit_impedance_magnitude():
    transformer = Transformer(
        name="TR1",
        primary_voltage=Voltage.from_volts(20000),
        secondary_voltage=Voltage.from_volts(400),
        rated_power=ApparentPower.from_kva(630),
        uk_percent=Percentage(6),
    )

    impedance = transformer.short_circuit_impedance()

    expected = (
        (6.0 / 100.0)
        * (400.0 ** 2)
        / (630.0 * 1000.0)
    )

    assert impedance.to_ohms() == pytest.approx(expected)