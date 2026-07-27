from __future__ import annotations

from dataclasses import dataclass, field

from openep.domain.electrical.value_objects import (
    Frequency,
    Impedance,
    Reactance,
    Resistance,
    ShortCircuitPower,
    Voltage,
)


@dataclass(frozen=True)
class ExternalGrid:
    """
    Represents the public utility grid.
    """

    name: str
    nominal_voltage: Voltage
    short_circuit_power: ShortCircuitPower
    frequency: Frequency = field(
        default_factory=lambda: Frequency.from_hertz(50)
    )

    def __post_init__(self) -> None:
        if not self.name.strip():
            raise ValueError("Grid name must not be empty.")

    def source_impedance(self) -> Impedance:
        """
        Calculates the equivalent source impedance.

        Z = U² / Sk

        For now the external grid is assumed to be purely
        resistive (X = 0 Ω). A future IEC 60909 extension
        will derive the resistance and reactance from the
        X/R ratio.
        """

        voltage = self.nominal_voltage.to_volts()
        short_circuit_power = self.short_circuit_power.to_va()

        impedance = (voltage * voltage) / short_circuit_power

        return Impedance(
            resistance=Resistance(impedance),
            reactance=Reactance(0.0),
        )

    def __str__(self) -> str:
        return (
            f"{self.name} "
            f"({self.nominal_voltage}, "
            f"{self.short_circuit_power})"
        )