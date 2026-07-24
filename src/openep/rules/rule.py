from __future__ import annotations

from abc import ABC, abstractmethod

from .context import RuleContext


class Rule(ABC):
    """
    Base class for all engineering rules.
    """

    @abstractmethod
    def execute(self, context: RuleContext) -> None:
        """
        Executes the rule and updates the context.
        """
        raise NotImplementedError