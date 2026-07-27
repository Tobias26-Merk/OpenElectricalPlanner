from __future__ import annotations

from openep.domain.electrical.calculation.load_calculator import (
    LoadCalculator,
)

from .context import RuleContext
from .rule import Rule


class OperatingCurrentRule(Rule):
    """
    Calculates the operating current of a circuit.

    Requires:
        ConnectedLoadRule
    """

    def __init__(self) -> None:
        self._calculator = LoadCalculator()

    def execute(self, context: RuleContext) -> None:
        connected_load = context.result.connected_load

        # Backwards compatibility
        if connected_load is None:
            connected_load = context.get("connected_load")

        if connected_load is None:
            raise ValueError(
                "ConnectedLoadRule must run before OperatingCurrentRule."
            )

        operating_current = self._calculator.operating_current(
            power_watts=connected_load,
            voltage=context.design.nominal_voltage,
        )

        context.result.operating_current = operating_current

        context.set(
            "operating_current",
            operating_current,
        )