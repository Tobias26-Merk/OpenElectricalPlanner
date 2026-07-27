from __future__ import annotations

from abc import ABC, abstractmethod

from openep.domain.electrical.network import ElectricalNetwork


class Study(ABC):
    """
    Base class for all engineering studies.

    A study operates on an ElectricalNetwork and produces
    a calculation result.
    """

    def __init__(
        self,
        network: ElectricalNetwork,
        name: str | None = None,
    ) -> None:
        self._network = network
        self._name = name or self.__class__.__name__

    @property
    def network(self) -> ElectricalNetwork:
        return self._network

    @property
    def name(self) -> str:
        return self._name

    @abstractmethod
    def calculate(self):
        """
        Executes the engineering study.
        """
        raise NotImplementedError