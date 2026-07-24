from __future__ import annotations

from openep.domain.electrical.cable.installation_conditions import (
    InstallationConditions,
)


class CableSelector:
    """
    Selects a minimum copper conductor cross-section
    based on operating current.

    This is the initial implementation and will later
    be extended with DIN VDE 0298-4 current-carrying
    capacity tables and voltage-drop calculations.
    """

    @staticmethod
    def select_cross_section(
        current: float,
        conditions: InstallationConditions,
    ) -> float:

        if current <= 16:
            return 1.5

        if current <= 20:
            return 2.5

        if current <= 25:
            return 4.0

        if current <= 32:
            return 6.0

        if current <= 40:
            return 10.0

        if current <= 63:
            return 16.0

        raise ValueError(
            f"No cable defined for {current:.1f} A."
        )