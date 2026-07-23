from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class PowerFactor:
    """
    Power factor (cos φ).
    """

    value: float

    def __post_init__(self) -> None:
        if not 0 <= self.value <= 1:
            raise ValueError("Power factor must be between 0 and 1.")

    def __str__(self) -> str:
        return f"{self.value:.2f}"