from openep.domain.electrical.distribution_board import DistributionBoard
from openep.domain.electrical.network.electrical_network import ElectricalNetwork
from openep.foundation.identifiers.entity_id import EntityId


def test_create_network():
    network = ElectricalNetwork()

    assert network.board_count == 0


def test_add_distribution_board():
    network = ElectricalNetwork()

    board = DistributionBoard(
        id=EntityId.new(),
        name="NSHV",
    )

    network.add_distribution_board(board)

    assert network.board_count == 1


def test_prevent_duplicate_distribution_boards():
    network = ElectricalNetwork()

    board = DistributionBoard(
        id=EntityId.new(),
        name="NSHV",
    )

    network.add_distribution_board(board)
    network.add_distribution_board(board)

    assert network.board_count == 1


def test_remove_distribution_board():
    network = ElectricalNetwork()

    board = DistributionBoard(
        id=EntityId.new(),
        name="NSHV",
    )

    network.add_distribution_board(board)
    network.remove_distribution_board(board)

    assert network.board_count == 0


def test_find_distribution_board():
    network = ElectricalNetwork()

    board = DistributionBoard(
        id=EntityId.new(),
        name="UV Produktion",
    )

    network.add_distribution_board(board)

    assert network.get_distribution_board("UV Produktion") is board


def test_find_unknown_distribution_board():
    network = ElectricalNetwork()

    assert network.get_distribution_board("XYZ") is None


def test_contains_distribution_board():
    network = ElectricalNetwork()

    board = DistributionBoard(
        id=EntityId.new(),
        name="UV Büro",
    )

    network.add_distribution_board(board)

    assert network.contains_distribution_board("UV Büro")
    assert not network.contains_distribution_board("UV Lager")