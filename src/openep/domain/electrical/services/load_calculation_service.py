from __future__ import annotations

from openep.domain.electrical.circuit import Circuit
from openep.domain.electrical.value_objects import (
    ApparentPower,
    Load,
    PowerFactor,
)


class LoadCalculationService:
    """
    Calculates the total electrical load of a circuit.
    """

    @staticmethod
    def calculate(circuit: Circuit) -> Load:
        total_va = sum(
            device.load.apparent_power.volt_amperes
            for device in circuit.devices
            if device.load is not None
        )

        return Load(
            apparent_power=ApparentPower.from_va(total_va),
            power_factor=PowerFactor(1.0),
        )