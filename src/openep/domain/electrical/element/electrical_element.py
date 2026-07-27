from __future__ import annotations

from abc import ABC
from abc import abstractmethod

from openep.domain.electrical.short_circuit.impedance import Impedance


class ElectricalElement(ABC):
    """
    Base class for every electrical element inside a network.

    Every element exposes at least

    - nominal voltage
    - impedance

    Additional behaviour is implemented by derived classes.
    """

    @property
    @abstractmethod
    def nominal_voltage(self) -> float:
        """
        Nominal voltage in volt.
        """
        raise NotImplementedError

    @property
    @abstractmethod
    def impedance(self) -> Impedance:
        """
        Equivalent impedance.
        """
        raise NotImplementedError