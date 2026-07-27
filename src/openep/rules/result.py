from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from openep.domain.electrical.calculation.voltage_drop import (
    VoltageDrop,
)
from openep.domain.electrical.cable.cable import Cable
from openep.domain.electrical.protection.breaker import Breaker


@dataclass(slots=True)
class RuleResult:
    """
    Result of the engineering rule engine.
    """

    connected_load: float | None = None

    operating_current: float | None = None

    breaker: Breaker | None = None

    cable: Cable | None = None

    voltage_drop: VoltageDrop | None = None

    passed: bool = True

    messages: list[str] = field(default_factory=list)

    values: dict[str, Any] = field(default_factory=dict)

    def add_message(self, message: str) -> None:
        self.messages.append(message)

    def set(self, key: str, value: Any) -> None:
        self.values[key] = value

    def get(self, key: str, default: Any = None) -> Any:
        return self.values.get(key, default)