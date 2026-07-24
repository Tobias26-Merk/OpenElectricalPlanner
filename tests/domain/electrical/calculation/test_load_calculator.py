from dataclasses import dataclass

from openep.domain.electrical.calculation.load_calculator import (
    LoadCalculator,
)


@dataclass
class DummyDevice:
    power: float


class DummyCircuit:
    def __init__(self):
        self.devices = []


def test_connected_load():
    circuit = DummyCircuit()

    circuit.devices.append(DummyDevice(100))
    circuit.devices.append(DummyDevice(250))
    circuit.devices.append(DummyDevice(150))

    assert LoadCalculator.connected_load(circuit) == 500


def test_operating_current():
    current = LoadCalculator.operating_current(
        power_watts=2300,
        voltage=230,
    )

    assert round(current, 2) == 10.0


def test_zero_voltage():
    import pytest

    with pytest.raises(ValueError):
        LoadCalculator.operating_current(
            1000,
            voltage=0,
        )