from __future__ import annotations

from dataclasses import dataclass, field

from openep.domain.electrical.circuit import Circuit
from openep.foundation.base.entity import Entity
from openep.foundation.identifiers.entity_id import EntityId


@dataclass(eq=False)
class DistributionBoard(Entity):
    """
    Represents an electrical distribution board.
    """

    id: EntityId
    name: str
    circuits: list[Circuit] = field(default_factory=list)

    def add_circuit(self, circuit: Circuit) -> None:
        """
        Adds a circuit to the distribution board.
        """
        if circuit not in self.circuits:
            self.circuits.append(circuit)

    def remove_circuit(self, circuit: Circuit) -> None:
        """
        Removes a circuit from the distribution board.
        """
        if circuit in self.circuits:
            self.circuits.remove(circuit)

    @property
    def circuit_count(self) -> int:
        return len(self.circuits)

    def __str__(self) -> str:
        return (
            f"DistributionBoard("
            f"name='{self.name}', "
            f"circuits={self.circuit_count})"
        )