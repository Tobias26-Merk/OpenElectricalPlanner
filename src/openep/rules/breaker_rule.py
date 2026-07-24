from __future__ import annotations

from openep.domain.electrical.protection.breaker_selector import (
    BreakerSelector,
)

from .context import RuleContext
from .rule import Rule


class BreakerRule(Rule):
    """
    Selects a suitable circuit breaker based on the already
    calculated operating current.
    """

    def __init__(self) -> None:
        self._selector = BreakerSelector()

    def execute(self, context: RuleContext) -> None:
        operating_current = context.result.operating_current

        # Backwards compatibility
        if operating_current is None:
            operating_current = context.get("operating_current")

        if operating_current is None:
            raise ValueError(
                "OperatingCurrentRule must run before BreakerRule."
            )

        breaker = self._selector.select(
            current=operating_current,
        )

        context.result.breaker = breaker

        context.set(
            "breaker",
            breaker,
        )