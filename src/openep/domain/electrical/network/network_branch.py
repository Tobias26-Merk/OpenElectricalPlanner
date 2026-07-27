from __future__ import annotations

from dataclasses import dataclass, field
from uuid import UUID, uuid4

from openep.domain.electrical.components import ElectricalComponent

from .network_node import NetworkNode


@dataclass(slots=True)
class NetworkBranch:
    """
    Represents a connection between two network nodes.

    A branch connects exactly two nodes and contains one electrical
    component (e.g. cable, transformer, breaker or busbar).
    """

    from_node: NetworkNode

    to_node: NetworkNode

    component: ElectricalComponent

    id: UUID = field(default_factory=uuid4)

    name: str = ""

    def __post_init__(self) -> None:
        self.from_node.add_component(self)
        self.to_node.add_component(self)