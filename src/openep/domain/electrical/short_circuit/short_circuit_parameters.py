from __future__ import annotations

from dataclasses import dataclass

from openep.standards.iec60909 import ShortCircuitCase


@dataclass(frozen=True, slots=True)
class ShortCircuitParameters:
    """
    Parameters for an IEC 60909 short-circuit calculation.

    This value object groups all configurable parameters of a
    short-circuit calculation. Additional parameters can be
    added in future versions without changing the public API
    of ShortCircuitCalculator.
    """

    case: ShortCircuitCase | None = None

    clearing_time: float = 1.0

    frequency: float = 50.0