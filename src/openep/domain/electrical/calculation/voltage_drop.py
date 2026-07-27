from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class VoltageDrop:
    """
    Value object representing a voltage drop.

    Stores both the absolute voltage drop in volts and the
    corresponding percentage relative to the nominal voltage.
    """

    volts: float
    percent: float

    def __post_init__(self) -> None:
        if self.volts < 0:
            raise ValueError("Voltage drop must not be negative.")

        if self.percent < 0:
            raise ValueError("Voltage drop percentage must not be negative.")

    @property
    def value(self) -> float:
        """
        Returns the voltage drop in volts.

        Exists for API consistency with other value objects.
        """
        return self.volts

    def within_limit(self, maximum_percent: float) -> bool:
        """
        Returns True if the voltage drop is within the given limit.
        """
        return self.percent <= maximum_percent

    def __float__(self) -> float:
        return float(self.volts)

    def __str__(self) -> str:
        return (
            f"{self.volts:.2f} V "
            f"({self.percent:.2f} %)"
        )