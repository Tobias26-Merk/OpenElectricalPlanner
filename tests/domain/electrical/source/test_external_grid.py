import pytest

from openep.domain.electrical.source.external_grid import ExternalGrid
from openep.domain.electrical.value_objects import (
    Frequency,
    Impedance,
    ShortCircuitPower,
    Voltage,
)


def test_create_external_grid():
    grid = ExternalGrid(
        name="Grid",
        nominal_voltage=Voltage.from_volts(400),
        short_circuit_power=ShortCircuitPower.from_kva(500),
    )

    assert grid.name == "Grid"
    assert grid.nominal_voltage == Voltage.from_volts(400)
    assert grid.short_circuit_power.to_kva() == pytest.approx(500)


def test_default_frequency():
    grid = ExternalGrid(
        name="Grid",
        nominal_voltage=Voltage.from_volts(400),
        short_circuit_power=ShortCircuitPower.from_kva(500),
    )

    assert grid.frequency == Frequency.from_hertz(50)


def test_invalid_name():
    with pytest.raises(ValueError):
        ExternalGrid(
            name="",
            nominal_voltage=Voltage.from_volts(400),
            short_circuit_power=ShortCircuitPower.from_kva(500),
        )


def test_string_representation():
    grid = ExternalGrid(
        name="Utility",
        nominal_voltage=Voltage.from_volts(400),
        short_circuit_power=ShortCircuitPower.from_kva(500),
    )

    assert "Utility" in str(grid)


def test_source_impedance_returns_impedance():
    grid = ExternalGrid(
        name="Utility",
        nominal_voltage=Voltage.from_volts(400),
        short_circuit_power=ShortCircuitPower.from_kva(500),
    )

    impedance = grid.source_impedance()

    assert isinstance(impedance, Impedance)


def test_source_impedance_value():
    grid = ExternalGrid(
        name="Utility",
        nominal_voltage=Voltage.from_volts(400),
        short_circuit_power=ShortCircuitPower.from_kva(500),
    )

    impedance = grid.source_impedance()

    expected = (400.0 ** 2) / (500.0 * 1000.0)

    assert impedance.resistance.ohms == pytest.approx(expected)
    assert impedance.reactance.ohms == pytest.approx(0.0)