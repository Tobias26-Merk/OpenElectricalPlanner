from __future__ import annotations

from openep.domain.electrical.cable.conductor_material import (
    ConductorMaterial,
)
from openep.domain.electrical.cable.current_capacity_record import (
    CurrentCapacityRecord,
)
from openep.domain.electrical.cable.installation_method import (
    InstallationMethod,
)


class CurrentCapacityTable:
    """
    Initial current carrying capacity table.

    Only installation method C is implemented.
    """

    TABLE = {

        (
            InstallationMethod.C,
            ConductorMaterial.COPPER,
        ): [

            CurrentCapacityRecord(
                ConductorMaterial.COPPER,
                1.5,
                18.5,
            ),

            CurrentCapacityRecord(
                ConductorMaterial.COPPER,
                2.5,
                24,
            ),

            CurrentCapacityRecord(
                ConductorMaterial.COPPER,
                4.0,
                32,
            ),

            CurrentCapacityRecord(
                ConductorMaterial.COPPER,
                6.0,
                41,
            ),

            CurrentCapacityRecord(
                ConductorMaterial.COPPER,
                10.0,
                57,
            ),

            CurrentCapacityRecord(
                ConductorMaterial.COPPER,
                16.0,
                76,
            ),
        ]
    }

    @classmethod
    def get(
        cls,
        method: InstallationMethod,
        material: ConductorMaterial,
    ):

        key = (method, material)

        if key not in cls.TABLE:
            raise ValueError(
                f"No table for {method} / {material}"
            )

        return cls.TABLE[key]