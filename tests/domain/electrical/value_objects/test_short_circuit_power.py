import pytest

from openep.domain.electrical.value_objects import (
    Current,
    ShortCircuitPower,
    Voltage,
)


def test_create_short_circuit_power():
    power = ShortCircuitPower.from_voltage_and_current(
        voltage=Voltage.from_volts(400),
        current=Current.from_amperes(1000),
    )

    assert power.to_kva() == pytest.approx(692.82, rel=1e-3)


def test_calculate_short_circuit_current():
    power = ShortCircuitPower.from_voltage_and_current(
        voltage=Voltage.from_volts(400),
        current=Current.from_amperes(1000),
    )

    current = power.short_circuit_current(
        Voltage.from_volts(400)
    )

    assert current.to_amperes() == pytest.approx(1000)