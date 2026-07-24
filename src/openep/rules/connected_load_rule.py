from openep.domain.electrical.calculation.load_calculator import LoadCalculator

from .context import RuleContext
from .rule import Rule


class ConnectedLoadRule(Rule):
    """Calculates the connected load of a circuit."""

    def __init__(self) -> None:
        self._calculator = LoadCalculator()

    def execute(self, context: RuleContext) -> None:
        connected_load = self._calculator.connected_load(context.circuit)

        # Typed result
        context.result.connected_load = connected_load

        # Backwards compatible key/value access
        context.set(
            "connected_load",
            connected_load,
        )