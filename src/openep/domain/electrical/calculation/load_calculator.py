from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from openep.domain.electrical.circuit import Circuit


class LoadCalculator:
    """
    Calculates the connected load of a circuit.
    """

    @staticmethod
    def connected_load(circuit: "Circuit") -> float:
        total = 0.0

        for device in circuit.devices:
            power = getattr(device, "power", None)

            if power is None:
                continue

            if hasattr(power, "watts"):
                total += power.watts
            else:
                total += float(power)

        return total

    @staticmethod
    def operating_current(
        power_watts: float,
        voltage: float = 230.0,
        power_factor: float = 1.0,
    ) -> float:
        if voltage <= 0:
            raise ValueError("Voltage must be greater than zero.")

        if power_factor <= 0:
            raise ValueError("Power factor must be greater than zero.")

        return power_watts / (voltage * power_factor)