from __future__ import annotations

from dataclasses import dataclass, field

from openep.domain.electrical.distribution_board import DistributionBoard


@dataclass
class ElectricalNetwork:
    """
    Represents the complete electrical network of a project.

    The network contains all distribution boards and later
    transformers, generators, UPS systems and photovoltaic systems.
    """

    distribution_boards: list[DistributionBoard] = field(default_factory=list)

    def add_distribution_board(self, board: DistributionBoard) -> None:
        if board not in self.distribution_boards:
            self.distribution_boards.append(board)

    def remove_distribution_board(self, board: DistributionBoard) -> None:
        if board in self.distribution_boards:
            self.distribution_boards.remove(board)

    @property
    def board_count(self) -> int:
        return len(self.distribution_boards)