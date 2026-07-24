from __future__ import annotations

from .context import RuleContext
from .result import RuleResult
from .rule import Rule


class RuleEngine:
    """
    Executes engineering rules sequentially.
    """

    def __init__(self) -> None:
        self._rules: list[Rule] = []

    def add_rule(self, rule: Rule) -> None:
        self._rules.append(rule)

    def calculate(self, context: RuleContext) -> RuleResult:
        result = RuleResult()

        for rule in self._rules:
            rule.execute(context)

        result.values.update(context.values)

        return result