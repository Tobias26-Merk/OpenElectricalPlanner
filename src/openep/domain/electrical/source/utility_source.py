from __future__ import annotations

from dataclasses import dataclass

from openep.domain.electrical.short_circuit import Impedance

from .supply_source import SupplySource


@dataclass(frozen=True, slots=True)
class UtilitySource(SupplySource):
    """
    Utility grid represented by its prospective
    short-circuit current.
    """

    nominal_voltage_value: float
    prospective_short_circuit_current: float

    @property
    def nominal_voltage(self) -> float:
        return self.nominal_voltage_value

    @property
    def impedance(self) -> Impedance:
        """
        Positive-sequence equivalent impedance
        of the supplying utility.

        Z = U / (√3 · Ik)
        """

        if self.prospective_short_circuit_current <= 0:
            raise ValueError(
                "Prospective short-circuit current must be > 0."
            )

        resistance = (
            self.nominal_voltage
            / (
                (3**0.5)
                * self.prospective_short_circuit_current
            )
        )

        return Impedance(
            resistance=resistance,
            reactance=0.0,
        )