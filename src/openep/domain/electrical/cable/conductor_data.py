from __future__ import annotations

from dataclasses import dataclass

from .conductor_material import ConductorMaterial


@dataclass(frozen=True, slots=True)
class ConductorProperties:
    """
    Physical conductor properties at 20 °C.
    """

    resistivity: float
    temperature_coefficient: float


_DATABASE = {
    ConductorMaterial.COPPER: ConductorProperties(
        resistivity=0.01786,
        temperature_coefficient=0.00393,
    ),
    ConductorMaterial.ALUMINIUM: ConductorProperties(
        resistivity=0.02826,
        temperature_coefficient=0.00403,
    ),
}


class ConductorDatabase:
    @staticmethod
    def properties(
        material: ConductorMaterial,
    ) -> ConductorProperties:
        return _DATABASE[material]