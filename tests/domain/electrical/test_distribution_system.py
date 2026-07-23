from openep.domain.electrical.circuit import Circuit
from openep.domain.electrical.distribution_board import DistributionBoard
from openep.domain.electrical.distribution_system import DistributionSystem
from openep.foundation.identifiers.entity_id import EntityId


def create_board(name: str) -> DistributionBoard:
    board = DistributionBoard(
        id=EntityId.new(),
        name=name,
    )

    board.add_circuit(
        Circuit(
            id=EntityId.new(),
            name="F1",
        )
    )

    return board


def test_create_distribution_system():
    system = DistributionSystem(
        id=EntityId.new(),
        name="Main Distribution",
    )

    assert system.name == "Main Distribution"
    assert system.board_count == 0


def test_add_board():
    system = DistributionSystem(
        id=EntityId.new(),
        name="Main Distribution",
    )

    board = create_board("UV Produktion")

    system.add_board(board)

    assert system.board_count == 1
    assert board in system.distribution_boards


def test_remove_board():
    system = DistributionSystem(
        id=EntityId.new(),
        name="Main Distribution",
    )

    board = create_board("UV Produktion")

    system.add_board(board)
    system.remove_board(board)

    assert system.board_count == 0


def test_prevent_duplicate_boards():
    system = DistributionSystem(
        id=EntityId.new(),
        name="Main Distribution",
    )

    board = create_board("UV Produktion")

    system.add_board(board)
    system.add_board(board)

    assert system.board_count == 1