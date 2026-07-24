from dataclasses import dataclass

from openep.domain.electrical.protection.circuit_breaker_selector import (
    CircuitBreakerSelector,
)


@dataclass
class DummyDevice:
    power: float


class DummyCircuit:
    def __init__(self):
        self.devices = []


def test_select_b10():
    circuit = DummyCircuit()
    circuit.devices.append(DummyDevice(1000))

    breaker = CircuitBreakerSelector.select(circuit)

    assert breaker.name == "B10"


def test_select_b16():
    circuit = DummyCircuit()
    circuit.devices.append(DummyDevice(3000))

    breaker = CircuitBreakerSelector.select(circuit)

    assert breaker.name == "B16"


def test_select_c20():
    circuit = DummyCircuit()
    circuit.devices.append(DummyDevice(4200))

    breaker = CircuitBreakerSelector.select(circuit)

    assert breaker.name == "C20"