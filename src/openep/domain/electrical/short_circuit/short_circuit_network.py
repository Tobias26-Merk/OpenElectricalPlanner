from __future__ import annotations

from dataclasses import dataclass

from .equivalent_impedance import EquivalentImpedance


@dataclass(frozen=True, slots=True)
class ShortCircuitNetwork:
    """
    Equivalent network for IEC 60909 calculations.

    The network is represented by its total positive-sequence
    equivalent impedance.
    """

    nominal_voltage: float

    equivalent_impedance: EquivalentImpedance

    @property
    def impedance(self) -> float:
        return self.equivalent_impedance.magnitude

    @property
    def short_circuit_current(self) -> float:
        if self.impedance <= 0:
            raise ValueError(
                "Equivalent impedance must be > 0."
            )

        return (
            self.nominal_voltage
            / ((3**0.5) * self.impedance)
        )