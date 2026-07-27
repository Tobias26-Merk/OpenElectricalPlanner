from __future__ import annotations

from dataclasses import dataclass

from openep.domain.electrical.value_objects import Impedance


@dataclass(frozen=True, slots=True)
class TheveninEquivalent:
    """
    Represents the Thevenin equivalent at the fault location.

    For the first implementation only the equivalent impedance
    is stored. Additional properties (voltage source, correction
    factors, etc.) can be added later.
    """

    impedance: Impedance