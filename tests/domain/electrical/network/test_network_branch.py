from openep.domain.electrical.components import ElectricalComponent
from openep.domain.electrical.network import (
    NetworkBranch,
    NetworkNode,
)


def test_branch_has_uuid():
    branch = NetworkBranch(
        from_node=NetworkNode(name="N1"),
        to_node=NetworkNode(name="N2"),
        component=ElectricalComponent(),
    )

    assert branch.id is not None


def test_branch_connects_nodes():
    n1 = NetworkNode(name="N1")
    n2 = NetworkNode(name="N2")

    branch = NetworkBranch(
        from_node=n1,
        to_node=n2,
        component=ElectricalComponent(),
    )

    assert branch in n1.components
    assert branch in n2.components


def test_branch_component():
    component = ElectricalComponent(name="Cable")

    branch = NetworkBranch(
        from_node=NetworkNode(name="N1"),
        to_node=NetworkNode(name="N2"),
        component=component,
    )

    assert branch.component is component


def test_branch_nodes():
    n1 = NetworkNode(name="A")
    n2 = NetworkNode(name="B")

    branch = NetworkBranch(
        from_node=n1,
        to_node=n2,
        component=ElectricalComponent(),
    )

    assert branch.from_node is n1
    assert branch.to_node is n2