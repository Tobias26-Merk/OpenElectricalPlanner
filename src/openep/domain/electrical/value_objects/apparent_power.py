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

        object.__setattr__(
            self,
            "volt_amperes",
            float(self.volt_amperes),
        )

    @classmethod
    def from_va(cls, value: float) -> "ApparentPower":
        return cls(value)

    @classmethod
    def from_kva(cls, value: float) -> "ApparentPower":
        if value < 0:
            raise ValueError("Apparent power must not be negative.")
        return cls(value * 1000.0)

    def to_va(self) -> float:
        return self.volt_amperes

    def to_kva(self) -> float:
        return self.volt_amperes / 1000.0

    def __float__(self) -> float:
        return self.volt_amperes

    def __str__(self) -> str:
        if self.volt_amperes >= 1000:
            return f"{self.to_kva():g} kVA"
        return f"{self.volt_amperes:g} VA"