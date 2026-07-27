from __future__ import annotations

from enum import Enum


class CircuitCategory(str, Enum):
    """
    Circuit categories according to IEC 60364.
    """

    LIGHTING = "lighting"

    SOCKET_OUTLETS = "socket_outlets"

    MOTOR = "motor"

    DISTRIBUTION = "distribution"

    OTHER = "other"


class IEC60364VoltageDropStandard:
    """
    IEC 60364 recommended maximum voltage drop.

    Values are expressed in percent.
    """

    _LIMITS = {
        CircuitCategory.LIGHTING: 3.0,
        CircuitCategory.SOCKET_OUTLETS: 5.0,
        CircuitCategory.MOTOR: 5.0,
        CircuitCategory.DISTRIBUTION: 3.0,
        CircuitCategory.OTHER: 5.0,
    }

    @classmethod
    def maximum_voltage_drop(
        cls,
        category: CircuitCategory,
    ) -> float:
        return cls._LIMITS[category]

    @classmethod
    def complies(
        cls,
        *,
        category: CircuitCategory,
        voltage_drop_percent: float,
    ) -> bool:
        return (
            voltage_drop_percent
            <= cls.maximum_voltage_drop(category)
        )