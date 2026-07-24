from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class CurrentCapacity:
    """
    Current-carrying capacity for one conductor cross-section.
    """

    cross_section: float

    current: float