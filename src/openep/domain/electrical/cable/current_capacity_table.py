from __future__ import annotations

from openep.domain.electrical.cable.current_capacity import CurrentCapacity
from openep.domain.electrical.cable.installation_method import InstallationMethod


class CurrentCapacityTable:
    """
    Initial current-carrying capacity table.

    The values are intentionally kept small and will later
    be replaced by complete DIN VDE 0298-4 tables.
    """

    TABLE = {

        InstallationMethod.C: [

            CurrentCapacity(1.5, 18.5),

            CurrentCapacity(2.5, 24),

            CurrentCapacity(4.0, 32),

            CurrentCapacity(6.0, 41),

            CurrentCapacity(10.0, 57),

            CurrentCapacity(16.0, 76),

        ]
    }

    @classmethod
    def get(cls, method: InstallationMethod):

        if method not in cls.TABLE:
            raise ValueError(f"No table for {method}")

        return cls.TABLE[method]