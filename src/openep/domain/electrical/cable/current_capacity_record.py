from __future__ import annotations

from dataclasses import dataclass

from openep.domain.electrical.cable.conductor_material import (
    ConductorMaterial,
)


@dataclass(frozen=True, slots=True)
class CurrentCapacityRecord:
    """
    One current carrying capacity table entry.
    """

    material: ConductorMaterial

    cross_section: float

    current: float