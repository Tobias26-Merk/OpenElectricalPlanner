from __future__ import annotations

from openep.domain.electrical.short_circuit.network_impedance_calculator import (
    NetworkImpedanceCalculator,
)
from openep.domain.electrical.short_circuit.thevenin_equivalent import (
    TheveninEquivalent,
)


class TheveninEquivalentCalculator:
    """
    Creates the Thevenin equivalent of an electrical network
    at the specified fault location.
    """

    @staticmethod
    def calculate(network, from_node, to_node) -> TheveninEquivalent:
        impedance = NetworkImpedanceCalculator.calculate_network(
            network,
            from_node,
            to_node,
        )

        return TheveninEquivalent(
            impedance=impedance,
        )