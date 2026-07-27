from __future__ import annotations

from enum import Enum


class ShortCircuitCase(str, Enum):
    """
    IEC 60909 calculation cases.
    """

    MAXIMUM = "maximum"
    MINIMUM = "minimum"


class VoltageFactor:
    """
    IEC 60909 voltage factor c.

    The voltage factor modifies the nominal voltage
    depending on the required short-circuit case.
    """

    MAXIMUM = 1.10
    MINIMUM = 0.95

    @classmethod
    def value(
        cls,
        case: ShortCircuitCase,
    ) -> float:
        if case is ShortCircuitCase.MAXIMUM:
            return cls.MAXIMUM

        return cls.MINIMUM