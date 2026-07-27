import pytest

from openep.domain.electrical.components import ElectricalComponent
from openep.domain.electrical.network import (
    ElectricalNetwork,
    NetworkBranch,
    NetworkNode,
)
from openep.domain.electrical.short_circuit import (
    ShortCircuitCalculator,
)
from openep.domain.electrical.value_objects import (
    Impedance,
    Reactance,
    Resistance,
)


class DummyComponent(ElectricalComponent):
    @property
    def impedance(self):
        return Impedance(
            Resistance.from_ohms(0.10),
            Reactance.from_ohms(0.20),
        )


def test_short_circuit_calculator_returns_initial_current():
    network = ElectricalNetwork()

    source = NetworkNode("Source")
    fault = NetworkNode("Fault")

    network.add_node(source)
    network.add_node(fault)

    network.add_branch(
        NetworkBranch(
            from_node=source,
            to_node=fault,
            component=DummyComponent(),
        )
    )

    current = ShortCircuitCalculator.calculate_network(
        network=network,
        from_node=source,
        to_node=fault,
        nominal_voltage=400.0,
    )

    expected = 400.0 / (
        3**0.5
        * Impedance(
            Resistance.from_ohms(0.10),
            Reactance.from_ohms(0.20),
        ).magnitude
    )

    assert current == pytest.approx(expected)