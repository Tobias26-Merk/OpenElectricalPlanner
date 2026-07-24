from __future__ import annotations

from openep.domain.electrical.calculation.voltage_drop_calculator import (
    VoltageDropCalculator,
)
from openep.domain.electrical.cable.cable_selector import CableSelector
from openep.domain.electrical.cable.current_capacity_table import (
    CurrentCapacityTable,
)
from openep.domain.electrical.cable.installation_conditions import (
    InstallationConditions,
)


class CableSizingService:
    """
    Determines the final conductor cross-section.

    Selection criteria:

    - Current carrying capacity
    - Maximum permissible voltage drop

    The larger required conductor is always selected.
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

        minimum = CableSelector.select_cross_section(
            current=current,
            conditions=conditions,
        )

        for entry in table:

            if entry.cross_section < minimum:
                continue

            drop = VoltageDropCalculator.voltage_drop_percent(
                current=current,
                length_m=conditions.length_m,
                cross_section_mm2=entry.cross_section,
            )

            if drop <= conditions.max_voltage_drop_percent:
                return entry.cross_section

        raise ValueError(
            "No conductor fulfills all requirements."
        )