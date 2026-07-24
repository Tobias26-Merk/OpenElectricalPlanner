from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class CableType:
    """
    Represents one cable type.
    """

    designation: str
    conductor_count: int
    material: str
    insulation: str
    voltage_rating: str


class CableCatalog:
    """
    Initial catalog of standard installation cables.
    """

    NYM_J = CableType(
        designation="NYM-J",
        conductor_count=3,
        material="Cu",
        insulation="PVC",
        voltage_rating="300/500 V",
    )

    NYY_J = CableType(
        designation="NYY-J",
        conductor_count=3,
        material="Cu",
        insulation="PVC",
        voltage_rating="0.6/1 kV",
    )

    H07RN_F = CableType(
        designation="H07RN-F",
        conductor_count=3,
        material="Cu",
        insulation="Rubber",
        voltage_rating="450/750 V",
    )