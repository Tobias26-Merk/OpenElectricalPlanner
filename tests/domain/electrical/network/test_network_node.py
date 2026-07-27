import pytest

from openep.domain.electrical.network.network_node import NetworkNode


def test_create_network_node():
    node = NetworkNode("N1")

    assert node.name == "N1"
    assert node.children == ()


def test_invalid_name():
    with pytest.raises(ValueError):
        NetworkNode("")


def test_add_child():
    child = NetworkNode("N2")
    parent = NetworkNode("N1")

    updated = parent.add_child(child)

    assert len(updated.children) == 1
    assert updated.children[0] == child


def test_add_multiple_children():
    n1 = NetworkNode("N1")
    n2 = NetworkNode("N2")
    n3 = NetworkNode("N3")

    updated = (
        n1
        .add_child(n2)
        .add_child(n3)
    )

    assert len(updated.children) == 2
    assert updated.children[0] == n2
    assert updated.children[1] == n3


def test_add_child_modifies_node():
    node = NetworkNode("N1")
    child = NetworkNode("N2")

    updated = node.add_child(child)

    assert updated is node
    assert len(node.children) == 1
    assert node.children[0] == child