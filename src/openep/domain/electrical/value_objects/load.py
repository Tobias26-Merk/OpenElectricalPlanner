from __future__ import annotations

from dataclasses import dataclass
from math import sqrt

from .apparent_power import ApparentPower
from .power_factor import PowerFactor
from .power import Power


@dataclass(frozen=True)
class Load:
    """
    Electrical load.
    """

    apparent_power: ApparentPower
    power_factor: PowerFactor

    @property
    def active_power(self) -> Power:
        return Power.from_watts(
            self.apparent_power.volt_amperes * self.power_factor.value
        )

    @property
    def reactive_power(self) -> float:
        s = self.apparent_power.volt_amperes
        p = self.active_power.watts

        return sqrt(max(0.0, s * s - p * p))

    def __str__(self) -> str:
        return (
            f"S={self.apparent_power}, "
            f"P={self.active_power}, "
            f"cosφ={self.power_factor}"
        )