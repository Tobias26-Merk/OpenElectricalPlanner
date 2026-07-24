from __future__ import annotations

from .context import RuleContext
from .result import RuleResult
from .rule import Rule


class RuleEngine:
    """
    Executes engineering rules sequentially.
    """

    def __init__(self, *rules: Rule) -> None:
        self._rules: list[Rule] = list(rules)

    def add(self, rule: Rule) -> "RuleEngine":
        self._rules.append(rule)
        return self

    def calculate(self, circuit: object) -> RuleResult:
        context = RuleContext(circuit)

        for rule in self._rules:
            rule.execute(context)

        return context.result