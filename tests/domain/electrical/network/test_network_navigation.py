from openep.domain.electrical.components import ElectricalComponent
from openep.domain.electrical.network import (
    ElectricalNetwork,
    NetworkBranch,
    NetworkNode,
)


def test_find_node():
    network = ElectricalNetwork()

    node = NetworkNode(name="Main")

    network.add_node(node)

    assert network.find_node("Main") is node


def test_find_unknown_node():
    network = ElectricalNetwork()

    assert network.find_node("Unknown") is None


def test_contains_node():
    network = ElectricalNetwork()

    node = NetworkNode(name="Main")

    network.add_node(node)

    assert network.contains_node("Main")
    assert not network.contains_node("XYZ")


def test_get_connected_branches():
    network = ElectricalNetwork()

    node_a = NetworkNode(name="A")
    node_b = NetworkNode(name="B")

    network.add_node(node_a)
    network.add_node(node_b)

    branch = NetworkBranch(
        from_node=node_a,
        to_node=node_b,
        component=ElectricalComponent(),
    )

    network.add_branch(branch)

    assert network.get_connected_branches(node_a) == [branch]
    assert network.get_connected_branches(node_b) == [branch]


def test_get_neighbor_nodes():
    network = ElectricalNetwork()

    node_a = NetworkNode(name="A")
    node_b = NetworkNode(name="B")

    network.add_node(node_a)
    network.add_node(node_b)

    branch = NetworkBranch(
        from_node=node_a,
        to_node=node_b,
        component=ElectricalComponent(),
    )

    network.add_branch(branch)

    assert network.get_neighbor_nodes(node_a) == [node_b]
    assert network.get_neighbor_nodes(node_b) == [node_a]


def test_get_neighbor_nodes_without_connections():
    network = ElectricalNetwork()

    node = NetworkNode(name="Single")

    network.add_node(node)

    assert network.get_neighbor_nodes(node) == []


def test_get_branch():
    network = ElectricalNetwork()

    node_a = NetworkNode(name="A")
    node_b = NetworkNode(name="B")

    network.add_node(node_a)
    network.add_node(node_b)

    branch = NetworkBranch(
        from_node=node_a,
        to_node=node_b,
        component=ElectricalComponent(),
    )

    network.add_branch(branch)

    assert network.get_branch(node_a, node_b) == branch


def test_get_unknown_branch_returns_none():
    network = ElectricalNetwork()

    node_a = NetworkNode(name="A")
    node_b = NetworkNode(name="B")

    network.add_node(node_a)
    network.add_node(node_b)

    assert network.get_branch(node_a, node_b) is None