from __future__ import annotations

from dataclasses import dataclass

from openep.domain.electrical.short_circuit import Impedance

from .supply_source import SupplySource


@dataclass(frozen=True, slots=True)
class TransformerSource(SupplySource):
    """
    Transformer represented by its rated power and
    short-circuit voltage (uk).
    """

    rated_power_va: float
    primary_voltage: float
    secondary_voltage: float
    uk_percent: float

    @property
    def nominal_voltage(self) -> float:
        return self.secondary_voltage

    @property
    def impedance(self) -> Impedance:
        """
        Positive-sequence transformer impedance.

        Z = (U² / S) · uk / 100
        """

        if self.rated_power_va <= 0:
            raise ValueError(
                "Rated power must be > 0."
            )

        if self.uk_percent <= 0:
            raise ValueError(
                "Short-circuit voltage must be > 0."
            )

        z_base = (
            self.secondary_voltage ** 2
            / self.rated_power_va
        )

        resistance = (
            z_base
            * self.uk_percent
            / 100
        )

        return Impedance(
            resistance=resistance,
            reactance=0.0,
        )