from __future__ import annotations

from enum import Enum


class FaultType(str, Enum):
    """
    IEC 60909 fault types.
    """

    THREE_PHASE = "three_phase"
    TWO_PHASE = "two_phase"
    TWO_PHASE_EARTH = "two_phase_earth"
    SINGLE_PHASE_EARTH = "single_phase_earth"