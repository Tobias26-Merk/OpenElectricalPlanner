from __future__ import annotations

from dataclasses import dataclass, field

from openep.domain.electrical.distribution_board import DistributionBoard
from openep.foundation.base.entity import Entity
from openep.foundation.identifiers.entity_id import EntityId


@dataclass(eq=False)
class DistributionSystem(Entity):
    """
    Represents a hierarchy of electrical distribution boards.
    """

    id: EntityId
    name: str
    distribution_boards: list[DistributionBoard] = field(default_factory=list)

    def add_board(self, board: DistributionBoard) -> None:
        """
        Adds a distribution board to the system.
        """
        if board not in self.distribution_boards:
            self.distribution_boards.append(board)

    def remove_board(self, board: DistributionBoard) -> None:
        """
        Removes a distribution board from the system.
        """
        if board in self.distribution_boards:
            self.distribution_boards.remove(board)

    @property
    def board_count(self) -> int:
        return len(self.distribution_boards)

    def __str__(self) -> str:
        return (
            f"DistributionSystem("
            f"name='{self.name}', "
            f"boards={self.board_count})"
        )