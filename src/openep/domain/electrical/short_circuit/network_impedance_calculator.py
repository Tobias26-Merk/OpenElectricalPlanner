from __future__ import annotations

from openep.domain.electrical.short_circuit.equivalent_impedance_calculator import (
    EquivalentImpedanceCalculator,
)
from openep.domain.electrical.value_objects import Impedance


class NetworkImpedanceCalculator:
    """
    Calculates the equivalent impedance of a network path.
    """

    @staticmethod
    def calculate(impedances: list[Impedance]) -> Impedance:
        return EquivalentImpedanceCalculator.series(impedances)

    @staticmethod
    def calculate_network(network, from_node, to_node) -> Impedance:
        path = network.find_path(from_node, to_node)

        if len(path) < 2:
            return EquivalentImpedanceCalculator.series([])

        impedances: list[Impedance] = []

        for current, nxt in zip(path[:-1], path[1:]):
            branch = network.get_branch(current, nxt)

            if branch is not None:
                impedances.append(branch.component.impedance)

        return EquivalentImpedanceCalculator.series(impedances)