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