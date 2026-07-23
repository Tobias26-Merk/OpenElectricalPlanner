from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class ApparentPower:
    """
    Apparent power in volt-amperes (VA).
    """

    volt_amperes: float

    def __post_init__(self) -> None:
        if self.volt_amperes < 0:
            raise ValueError("Apparent power must not be negative.")

    @classmethod
    def from_va(cls, value: float) -> "ApparentPower":
        return cls(value)

    def __str__(self) -> str:
        return f"{self.volt_amperes:g} VA"