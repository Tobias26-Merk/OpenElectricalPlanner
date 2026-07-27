from __future__ import annotations

from openep.domain.electrical.cable.cable import Cable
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
from openep.foundation.identifiers.entity_id import EntityId
from openep.foundation.units.length import Length


class CableFactory:
    """
    Creates domain Cable entities.
    """

    @staticmethod
    def create(
        cross_section: float,
        *,
        length: Length,
        installation_method: InstallationMethod,
        material: ConductorMaterial = ConductorMaterial.COPPER,
        cable_type: CableType = CableType.NYM,
        insulation: InsulationType = InsulationType.PVC,
    ) -> Cable:

        designation = (
            f"{cable_type.value} "
            f"3x{cross_section:g} mm²"
        )

        return Cable(
            id=EntityId.new(),
            designation=designation,
            cross_section=cross_section,
            length=length,
            type=cable_type,
            material=material,
            insulation=insulation,
            installation_method=installation_method,
        )