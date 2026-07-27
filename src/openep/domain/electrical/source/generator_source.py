from __future__ import annotations

from math import sqrt

from .supply_source import SupplySource
from openep.domain.electrical.short_circuit.impedance import Impedance


class GeneratorSource(SupplySource):
    """
    Synchronous generator according to IEC 60909.

    The generator impedance is calculated from the
    rated apparent power and the subtransient reactance.
    """

    def __init__(
        self,
        rated_power_va: float,
        nominal_voltage: float,
        xd_pp_percent: float,
    ) -> None:
        self._rated_power = rated_power_va
        self._nominal_voltage = nominal_voltage
        self._xd_pp_percent = xd_pp_percent

        z_base = (nominal_voltage ** 2) / rated_power_va
        x = z_base * xd_pp_percent / 100.0

        self._impedance = Impedance(
            resistance=0.0,
            reactance=x,
        )

    @property
    def nominal_voltage(self) -> float:
        return self._nominal_voltage

    @property
    def impedance(self) -> Impedance:
        return self._impedance

    @property
    def source_impedance(self) -> float:
        return self._impedance.magnitude

    @property
    def short_circuit_current(self) -> float:
        return (
            self.nominal_voltage
            / (sqrt(3.0) * self.source_impedance)
        )