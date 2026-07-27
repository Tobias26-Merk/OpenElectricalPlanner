from openep.domain.electrical.components import ElectricalComponent
from openep.domain.electrical.network import (
    ElectricalNetwork,
    NetworkBranch,
    NetworkNode,
)


def test_add_node():
    network = ElectricalNetwork()

    node = NetworkNode(name="Main")

    network.add_node(node)

    assert network.node_count == 1


def test_add_branch():
    network = ElectricalNetwork()

    branch = NetworkBranch(
        from_node=NetworkNode(name="A"),
        to_node=NetworkNode(name="B"),
        component=ElectricalComponent(),
    )

    network.add_branch(branch)

    assert network.branch_count == 1


def test_prevent_duplicate_nodes():
    network = ElectricalNetwork()

    node = NetworkNode(name="Main")

    network.add_node(node)
    network.add_node(node)

    assert network.node_count == 1


def test_prevent_duplicate_branches():
    network = ElectricalNetwork()

    branch = NetworkBranch(
        from_node=NetworkNode(name="A"),
        to_node=NetworkNode(name="B"),
        component=ElectricalComponent(),
    )

    network.add_branch(branch)
    network.add_branch(branch)

    assert network.branch_count == 1