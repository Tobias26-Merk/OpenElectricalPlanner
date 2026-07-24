from __future__ import annotations

from openep.domain.electrical.cable.current_capacity_table import (
    CurrentCapacityTable,
)
from openep.domain.electrical.cable.installation_conditions import (
    InstallationConditions,
)


class CableSelector:
    """
    Selects the minimum conductor cross-section for the
    specified operating current.

    A conservative sizing strategy is used:
    If the operating current is exactly equal to the
    permissible current of a conductor, the next larger
    conductor cross-section is selected.
    """

    @staticmethod
    def select_cross_section(
        current: float,
        conditions: InstallationConditions,
    ) -> float:

        table = CurrentCapacityTable.get(
            conditions.method,
            conditions.material,
        )

        for entry in table:

            # Conservative design:
            # current must remain below the permissible value.
            if current < entry.current:
                return entry.cross_section

        raise ValueError(
            f"No suitable cable found for {current:.1f} A."
        )