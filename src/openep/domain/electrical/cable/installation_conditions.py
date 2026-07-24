from __future__ import annotations

from dataclasses import dataclass

from openep.domain.electrical.cable.conductor_material import (
    ConductorMaterial,
)
from openep.domain.electrical.cable.installation_method import (
    InstallationMethod,
)


@dataclass(slots=True)
class InstallationConditions:
    """
    Installation parameters used for cable sizing.
    """

    method: InstallationMethod

    material: ConductorMaterial = ConductorMaterial.COPPER

    ambient_temperature: float = 30.0

    grouped_circuits: int = 1

    length_m: float = 0.0

    max_voltage_drop_percent: float = 3.0