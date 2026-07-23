from __future__ import annotations

from dataclasses import dataclass, field

from openep.domain.electrical.network.electrical_network import ElectricalNetwork
from openep.foundation.base.entity import Entity


@dataclass(eq=False)
class Project(Entity):
    """
    Root object of an electrical planning project.
    """

    name: str
    description: str = ""
    electrical_network: ElectricalNetwork = field(
        default_factory=ElectricalNetwork
    )