from __future__ import annotations

from dataclasses import dataclass
from math import sqrt

from openep.domain.electrical.value_objects.apparent_power import (
    ApparentPower,
)
from openep.domain.electrical.value_objects.current import Current
from openep.domain.electrical.value_objects.voltage import Voltage


@dataclass(frozen=True)
class ShortCircuitPower(ApparentPower):
    """
    IEC 60909 short-circuit apparent power.
    """

    @classmethod
    def from_voltage_and_current(
        cls,
        *,
        voltage: Voltage,
        current: Current,
    ) -> "ShortCircuitPower":
        return cls(
            sqrt(3)
            * voltage.to_volts()
            * current.to_amperes()
        )

    def short_circuit_current(
        self,
        voltage: Voltage,
    ) -> Current:
        return Current.from_amperes(
            self.volt_amperes
            / (
                sqrt(3)
                * voltage.to_volts()
            )
        )