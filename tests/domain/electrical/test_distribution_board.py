from openep.domain.electrical.circuit import Circuit
from openep.domain.electrical.distribution_board import DistributionBoard
from openep.foundation.identifiers.entity_id import EntityId


def test_create_distribution_board():
    board = DistributionBoard(
        id=EntityId.new(),
        name="DB-1",
    )

    assert board.name == "DB-1"
    assert board.circuit_count == 0
    assert board.child_board_count == 0
    assert board.parent_board is None


def test_add_circuit():
    board = DistributionBoard(
        id=EntityId.new(),
        name="DB-1",
    )

    circuit = Circuit(
        id=EntityId.new(),
        name="F1",
    )

    board.add_circuit(circuit)

    assert board.circuit_count == 1
    assert circuit in board.circuits


def test_create_circuit():
    board = DistributionBoard(
        id=EntityId.new(),
        name="DB-1",
    )

    c1 = board.create_circuit()
    c2 = board.create_circuit()
    c3 = board.create_circuit()

    assert c1.name == "F1"
    assert c2.name == "F2"
    assert c3.name == "F3"

    assert board.circuit_count == 3


def test_fill_gap_after_deleted_circuit():
    board = DistributionBoard(
        id=EntityId.new(),
        name="DB-1",
    )

    c1 = board.create_circuit()
    c2 = board.create_circuit()
    c3 = board.create_circuit()

    board.remove_circuit(c2)

    c4 = board.create_circuit()

    assert c1.name == "F1"
    assert c3.name == "F3"
    assert c4.name == "F2"

    assert board.circuit_count == 3


def test_remove_circuit():
    board = DistributionBoard(
        id=EntityId.new(),
        name="DB-1",
    )

    circuit = Circuit(
        id=EntityId.new(),
        name="F1",
    )

    board.add_circuit(circuit)
    board.remove_circuit(circuit)

    assert board.circuit_count == 0


def test_prevent_duplicate_circuits():
    board = DistributionBoard(
        id=EntityId.new(),
        name="DB-1",
    )

    circuit = Circuit(
        id=EntityId.new(),
        name="F1",
    )

    board.add_circuit(circuit)
    board.add_circuit(circuit)

    assert board.circuit_count == 1


def test_add_child_distribution_board():
    main = DistributionBoard(
        id=EntityId.new(),
        name="NSHV",
    )

    sub = DistributionBoard(
        id=EntityId.new(),
        name="UV Produktion",
    )

    main.add_child_board(sub)

    assert main.child_board_count == 1
    assert sub in main.child_boards
    assert sub.parent_board is main


def test_prevent_duplicate_child_boards():
    main = DistributionBoard(
        id=EntityId.new(),
        name="NSHV",
    )

    sub = DistributionBoard(
        id=EntityId.new(),
        name="UV Produktion",
    )

    main.add_child_board(sub)
    main.add_child_board(sub)

    assert main.child_board_count == 1


def test_remove_child_distribution_board():
    main = DistributionBoard(
        id=EntityId.new(),
        name="NSHV",
    )

    sub = DistributionBoard(
        id=EntityId.new(),
        name="UV Produktion",
    )

    main.add_child_board(sub)
    main.remove_child_board(sub)

    assert main.child_board_count == 0
    assert sub.parent_board is None