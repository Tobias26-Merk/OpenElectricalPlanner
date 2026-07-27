from __future__ import annotations

from dataclasses import dataclass

from openep.domain.electrical.value_objects import (
    Impedance,
    Length,
    Reactance,
    Resistance,
)


@dataclass(slots=True)
class Line:
    """
    Represents an electrical line.
    """

    name: str
    length: Length
    resistance: Resistance
    reactance: Reactance

    def __post_init__(self) -> None:
        if not self.name.strip():
            raise ValueError("Line name must not be empty.")

    @property
    def impedance(self) -> Impedance:
        return Impedance(
            resistance=self.resistance,
            reactance=self.reactance,
        )

    def __str__(self) -> str:
        return self.name