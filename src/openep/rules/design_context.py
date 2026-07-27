from __future__ import annotations

from dataclasses import dataclass, field

from openep.domain.electrical.cable.installation_conditions import (
    InstallationConditions,
)
from openep.domain.electrical.cable.installation_method import (
    InstallationMethod,
)


@dataclass(slots=True)
class DesignContext:
    """
    Engineering parameters shared across the complete rule pipeline.
    """

    nominal_voltage: float = 230.0

    frequency: float = 50.0

    phases: int = 1

    installation: InstallationConditions = field(
        default_factory=lambda: InstallationConditions(
            method=InstallationMethod.C,
        )
    )