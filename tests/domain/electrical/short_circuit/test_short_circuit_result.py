from __future__ import annotations

from dataclasses import dataclass

from openep.domain.electrical.value_objects import (
    Current,
    PeakShortCircuitCurrent,
)


@dataclass(frozen=True, slots=True)
class ShortCircuitResult:
    """
    Result of an IEC 60909 short-circuit calculation.

    Only the initial symmetrical short-circuit current (Ik")
    is calculated at the moment. The remaining values are
    prepared for future IEC 60909 implementations.
    """

    ik: float

    ip: float | None = None

    ith: float | None = None

    source_impedance: float = 0.0

    nominal_voltage: float = 0.0

    @property
    def initial_current(self) -> Current:
        """
        Returns the initial symmetrical short-circuit current
        as a Current value object.
        """
        return Current.from_amperes(self.ik)

    @property
    def peak_current(
        self,
    ) -> PeakShortCircuitCurrent | None:
        """
        Returns the peak short-circuit current as a value object.
        """
        if self.ip is None:
            return None

        return PeakShortCircuitCurrent.from_amperes(
            self.ip
        )

    @property
    def short_circuit_power(self) -> float:
        """
        Returns the short-circuit apparent power in VA.

        Formula:
            Sk = √3 · Un · Ik
        """

        return (
            3**0.5
            * self.nominal_voltage
            * self.ik
        )