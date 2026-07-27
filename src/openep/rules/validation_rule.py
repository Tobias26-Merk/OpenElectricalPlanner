from __future__ import annotations

from .context import RuleContext
from .rule import Rule


class ValidationRule(Rule):
    """
    Performs a final engineering validation after all
    calculation rules have finished.
    """

    MAX_VOLTAGE_DROP_PERCENT = 3.0

    def execute(self, context: RuleContext) -> None:
        result = context.result

        if result.breaker is None:
            result.passed = False
            result.add_message(
                "No circuit breaker selected."
            )

        if result.cable is None:
            result.passed = False
            result.add_message(
                "No cable selected."
            )

        if result.operating_current is None:
            result.passed = False
            result.add_message(
                "Operating current not calculated."
            )

        voltage_drop = result.voltage_drop

        if voltage_drop is None:
            result.add_message(
                "Voltage drop not calculated."
            )
            return

        if (
            voltage_drop.percent
            > self.MAX_VOLTAGE_DROP_PERCENT
        ):
            result.add_message(
                f"Voltage drop exceeds "
                f"{self.MAX_VOLTAGE_DROP_PERCENT:.1f}% "
                f"({voltage_drop.percent:.2f}%)."
            )