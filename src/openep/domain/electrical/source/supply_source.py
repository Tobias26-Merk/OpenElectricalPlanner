from __future__ import annotations

from abc import ABC
from abc import abstractmethod

from openep.domain.electrical.short_circuit import Impedance


class SupplySource(ABC):
    """
    Base class for every electrical supply source.
    """

    @property
    @abstractmethod
    def nominal_voltage(self) -> float:
        """
        Nominal line voltage in Volt.
        """

    @property
    @abstractmethod
    def impedance(self) -> Impedance:
        """
        Positive-sequence source impedance.
        """

    @property
    def source_impedance(self) -> float:
        """
        Compatibility property.

        Will remain until all calculations are migrated
        to the Impedance value object.
        """

        return self.impedance.magnitude

    @property
    def short_circuit_current(self) -> float:
        """
        Initial symmetrical short-circuit current.

        Ik = U / (√3 · Z)
        """

        z = self.impedance.magnitude

        if z <= 0:
            raise ValueError(
                "Source impedance must be > 0."
            )

        return self.nominal_voltage / ((3**0.5) * z)