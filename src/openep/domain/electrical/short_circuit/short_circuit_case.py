from __future__ import annotations

from enum import Enum


class ShortCircuitCase(str, Enum):
    """
    IEC 60909 short-circuit calculation case.
    """

    MAXIMUM = "maximum"
    MINIMUM = "minimum"