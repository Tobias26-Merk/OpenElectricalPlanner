from openep.domain.electrical.calculation.load_calculator import LoadCalculator

from .context import RuleContext
from .rule import Rule


class OperatingCurrentRule(Rule):
    """Calculates the operating current of a circuit."""

    def __init__(self) -> None:
        self._calculator = LoadCalculator()

    def execute(self, context: RuleContext) -> None:
        # Prefer the typed result model
        connected_load = context.result.connected_load

        # Backwards compatibility for existing code/tests
        if connected_load is None:
            connected_load = context.get("connected_load")

        if connected_load is None:
            raise ValueError(
                "ConnectedLoadRule must run before OperatingCurrentRule."
            )

        operating_current = self._calculator.operating_current(
            power=connected_load,
        )

        # Store in the typed result
        context.result.operating_current = operating_current

        # Store in the generic dictionary for backwards compatibility
        context.set(
            "operating_current",
            operating_current,
        )