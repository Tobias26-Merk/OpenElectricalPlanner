from __future__ import annotations

from dataclasses import dataclass, field

from openep.domain.electrical.circuit import Circuit
from openep.foundation.base.entity import Entity
from openep.foundation.identifiers.entity_id import EntityId


@dataclass(eq=False)
class DistributionBoard(Entity):
    """
    Represents an electrical distribution board.

    A distribution board may contain circuits and child distribution
    boards. This allows modelling of hierarchical electrical networks
    (e.g. Main Distribution -> Sub Distribution).
    """

    id: EntityId
    name: str

    circuits: list[Circuit] = field(default_factory=list)

    parent_board: DistributionBoard | None = None
    child_boards: list[DistributionBoard] = field(default_factory=list)

    def add_circuit(self, circuit: Circuit) -> None:
        """
        Adds a circuit to the distribution board.
        """
        if circuit not in self.circuits:
            self.circuits.append(circuit)

    def create_circuit(self) -> Circuit:
        """
        Creates a new circuit using the next free circuit number.

        Example:
            Existing: F1, F2, F4
            Creates : F3
        """

        used_numbers = {
            int(circuit.name[1:])
            for circuit in self.circuits
            if circuit.name.startswith("F")
            and circuit.name[1:].isdigit()
        }

        number = 1

        while number in used_numbers:
            number += 1

        circuit = Circuit(
            id=EntityId.new(),
            name=f"F{number}",
        )

        self.add_circuit(circuit)

        return circuit

    def remove_circuit(self, circuit: Circuit) -> None:
        """
        Removes a circuit from the distribution board.
        """
        if circuit in self.circuits:
            self.circuits.remove(circuit)

    def add_child_board(self, board: DistributionBoard) -> None:
        """
        Adds a child distribution board.

        Example:

            NSHV
             ├── UV Produktion
             ├── UV Büro
             └── UV Lager
        """
        if board not in self.child_boards:
            self.child_boards.append(board)
            board.parent_board = self

    def remove_child_board(self, board: DistributionBoard) -> None:
        """
        Removes a child distribution board.
        """
        if board in self.child_boards:
            self.child_boards.remove(board)
            board.parent_board = None

    @property
    def circuit_count(self) -> int:
        return len(self.circuits)

    @property
    def child_board_count(self) -> int:
        return len(self.child_boards)

    def __str__(self) -> str:
        return (
            f"DistributionBoard("
            f"name='{self.name}', "
            f"circuits={self.circuit_count}, "
            f"child_boards={self.child_board_count})"
        )