from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass(slots=True)
class RuleResult:
    """
    Final engineering result.
    """

    passed: bool = True

    values: dict[str, Any] = field(default_factory=dict)

    messages: list[str] = field(default_factory=list)

    def add_message(self, message: str) -> None:
        self.messages.append(message)

    def set(self, key: str, value: Any) -> None:
        self.values[key] = value