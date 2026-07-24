from __future__ import annotations

from abc import ABC, abstractmethod

from .context import RuleContext


class Rule(ABC):
    """
    Base class for every engineering rule.
    """

    @abstractmethod
    def execute(self, context: RuleContext) -> None:
        """
        Executes the rule.
        """
        raise NotImplementedError