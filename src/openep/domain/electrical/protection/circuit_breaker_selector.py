from __future__ import annotations

from typing import TYPE_CHECKING

from openep.domain.electrical.calculation.load_calculator import (
    LoadCalculator,
)
from openep.domain.electrical.protection.breaker import Breaker
from openep.domain.electrical.protection.breaker_selector import (
    BreakerSelector,
)

if TYPE_CHECKING:
    from openep.domain.electrical.circuit import Circuit


class CircuitBreakerSelector:
    """
    Selects a standard breaker directly from a circuit.
    """

    @staticmethod
    def select(circuit: "Circuit") -> Breaker:
        connected_load = LoadCalculator.connected_load(circuit)

        current = LoadCalculator.operating_current(
            power_watts=connected_load,
            voltage=230.0,
        )

        return BreakerSelector.select(current)