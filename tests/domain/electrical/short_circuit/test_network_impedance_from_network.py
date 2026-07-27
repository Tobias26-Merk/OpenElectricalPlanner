import pytest

from openep.domain.electrical.components import ElectricalComponent
from openep.domain.electrical.network import (
    ElectricalNetwork,
    NetworkBranch,
    NetworkNode,
)
from openep.domain.electrical.short_circuit.network_impedance_calculator import (
    NetworkImpedanceCalculator,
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


def test_network_path_impedance():
    network = ElectricalNetwork()

    a = NetworkNode("A")
    b = NetworkNode("B")

    network.add_node(a)
    network.add_node(b)

    network.add_branch(
        NetworkBranch(
            from_node=a,
            to_node=b,
            component=DummyComponent(),
        )
    )

    result = NetworkImpedanceCalculator.calculate_network(
        network,
        a,
        b,
    )

    assert result.resistance.ohms == pytest.approx(0.10)
    assert result.reactance.ohms == pytest.approx(0.20)