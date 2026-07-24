from __future__ import annotations

from openep.domain.electrical.calculation.load_calculator import LoadCalculator

from .context import RuleContext
from .rule import Rule


class OperatingCurrentRule(Rule):
    """
    Calculates the operating current from the connected load.
    """

    def __init__(self) -> None:
        self._calculator = LoadCalculator()

    def execute(self, context: RuleContext) -> None:
        connected_load = context.get("connected_load")

        if connected_load is None:
            raise ValueError(
                "connected_load must be calculated before OperatingCurrentRule."
            )

        operating_current = self._calculator.operating_current(
            power=connected_load,
        )

        context.set(
            "operating_current",
            operating_current,
        )