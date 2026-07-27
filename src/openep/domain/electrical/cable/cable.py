from __future__ import annotations

from dataclasses import dataclass

from openep.domain.electrical.cable.cable_type import CableType
from openep.domain.electrical.cable.conductor_material import (
    ConductorMaterial,
)
from openep.domain.electrical.cable.insulation_type import (
    InsulationType,
)
from openep.domain.electrical.cable.installation_method import (
    InstallationMethod,
)
from openep.foundation.base.entity import Entity
from openep.foundation.identifiers.entity_id import EntityId
from openep.foundation.units.length import Length


@dataclass(eq=False)
class Cable(Entity):
    """
    Represents an electrical cable.
    """

    id: EntityId

    designation: str

    cross_section: float

    length: Length

    type: CableType

    material: ConductorMaterial

    insulation: InsulationType

    installation_method: InstallationMethod

    def __str__(self) -> str:
        return (
            f"{self.designation} "
            f"({self.type.value}, "
            f"{self.length})"
        )