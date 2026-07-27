from __future__ import annotations

from collections.abc import Iterable

from .context import RuleContext
from .result import RuleResult
from .rule import Rule


class RuleEngine:
    """
    Executes engineering rules sequentially.
    """

    def __init__(self, *rules: Rule):
        self._rules: list[Rule] = list(rules)

    @property
    def rules(self) -> tuple[Rule, ...]:
        """
        Returns the registered rules.
        """
        return tuple(self._rules)

    def add(self, rule: Rule) -> "RuleEngine":
        """
        Adds a rule and returns the engine to allow fluent chaining.

        Example:
            RuleEngine().add(MyRule()).add(MyOtherRule())
        """
        self._rules.append(rule)
        return self

    def add_rule(self, rule: Rule) -> None:
        """
        Backwards-compatible alias.
        """
        self.add(rule)

    def extend(self, rules: Iterable[Rule]) -> "RuleEngine":
        """
        Adds multiple rules.
        """
        self._rules.extend(rules)
        return self

    def calculate(self, circuit):
        """
        Executes all registered rules.
        """
        result = RuleResult()

        context = RuleContext(
            circuit=circuit,
            result=result,
        )

        for rule in self._rules:
            rule.execute(context)

            if not context.result.passed:
                break

        return context.result