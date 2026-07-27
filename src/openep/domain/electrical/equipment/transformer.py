from __future__ import annotations

from dataclasses import dataclass, field

from openep.domain.electrical.value_objects import (
    ApparentPower,
    Frequency,
    Impedance,
    Reactance,
    Resistance,
    Voltage,
)
from openep.foundation.value_objects.percentage import Percentage


@dataclass(frozen=True, slots=True)
class Transformer:
    """
    Immutable transformer domain entity.

    Represents the electrical nameplate data of a transformer.
    """

    name: str
    primary_voltage: Voltage
    secondary_voltage: Voltage
    rated_power: ApparentPower
    uk_percent: Percentage
    frequency: Frequency = field(
        default_factory=lambda: Frequency.from_hertz(50)
    )

    def __post_init__(self) -> None:
        if not self.name.strip():
            raise ValueError(
                "Transformer name must not be empty."
            )

    def short_circuit_impedance(self) -> Impedance:
        """
        Calculates the transformer short-circuit impedance.

        Zk = (uk / 100) * (U² / Sn)

        The current implementation assumes a purely resistive
        impedance (X = 0 Ω). A later IEC 60909 extension will
        derive the R/X components from transformer data.
        """

        voltage = self.secondary_voltage.to_volts()
        apparent_power = self.rated_power.to_va()

        impedance = (
            self.uk_percent.as_fraction()
            * (voltage * voltage)
            / apparent_power
        )

        return Impedance(
            resistance=Resistance(impedance),
            reactance=Reactance(0.0),
        )

    def __str__(self) -> str:
        return (
            f"{self.name} "
            f"({self.primary_voltage} / "
            f"{self.secondary_voltage}, "
            f"{self.rated_power})"
        )