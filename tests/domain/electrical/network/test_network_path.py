from openep.domain.electrical.components import ElectricalComponent
from openep.domain.electrical.network import (
    ElectricalNetwork,
    NetworkBranch,
    NetworkNode,
)


def connect(network, a, b):
    network.add_branch(
        NetworkBranch(
            from_node=a,
            to_node=b,
            component=ElectricalComponent(),
        )
    )


def test_find_path_single():
    network = ElectricalNetwork()

    node = NetworkNode(name="A")

    network.add_node(node)

    assert network.find_path(node, node) == [node]


def test_find_path_two_nodes():
    network = ElectricalNetwork()

    a = NetworkNode(name="A")
    b = NetworkNode(name="B")

    network.add_node(a)
    network.add_node(b)

    connect(network, a, b)

    assert network.find_path(a, b) == [a, b]


def test_find_path_three_nodes():
    network = ElectricalNetwork()

    a = NetworkNode(name="A")
    b = NetworkNode(name="B")
    c = NetworkNode(name="C")

    network.add_node(a)
    network.add_node(b)
    network.add_node(c)

    connect(network, a, b)
    connect(network, b, c)

    assert network.find_path(a, c) == [a, b, c]


def test_find_path_not_connected():
    network = ElectricalNetwork()

    a = NetworkNode(name="A")
    b = NetworkNode(name="B")

    network.add_node(a)
    network.add_node(b)

    assert network.find_path(a, b) == []