from __future__ import annotations

from dataclasses import dataclass

from openep.foundation.base.value_object import ValueObject

from .current import Current
from .current_type import CurrentType
from .frequency import Frequency
from .phase_count import PhaseCount
from .voltage import Voltage


@dataclass(frozen=True)
class ElectricalRating(ValueObject):
    """
    Electrical characteristics of an electrical device.
    """

    voltage: Voltage
    current: Current
    frequency: Frequency
    phases: PhaseCount
    current_type: CurrentType

    def __str__(self) -> str:
        return (
            f"{self.voltage}, "
            f"{self.current}, "
            f"{self.frequency}, "
            f"{int(self.phases)}-phase, "
            f"{self.current_type}"
        )