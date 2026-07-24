from __future__ import annotations

from enum import Enum


class ConductorMaterial(str, Enum):
    """
    Electrical conductor materials.
    """

    COPPER = "Cu"

    ALUMINIUM = "Al"