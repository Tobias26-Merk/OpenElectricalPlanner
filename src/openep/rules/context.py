from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .design_context import DesignContext
from .result import RuleResult


@dataclass(slots=True)
class RuleContext:
    """
    Shared context passed through the complete rule engine.
    """

    circuit: object

    design: DesignContext = field(default_factory=DesignContext)

    result: RuleResult = field(default_factory=RuleResult)

    values: dict[str, Any] = field(default_factory=dict)

    def set(self, key: str, value: Any) -> None:
        self.values[key] = value
        self.result.set(key, value)

    def get(self, key: str, default: Any = None) -> Any:
        return self.values.get(key, default)