from __future__ import annotations

from dataclasses import dataclass

from .impedance import Impedance


@dataclass(frozen=True, slots=True)
class EquivalentImpedance:
    """
    Equivalent impedance consisting of one or more
    connected impedances.
    """

    impedance: Impedance

    @classmethod
    def from_impedance(
        cls,
        impedance: Impedance,
    ) -> "EquivalentImpedance":
        return cls(
            impedance=impedance,
        )

    def series(
        self,
        other: "EquivalentImpedance",
    ) -> "EquivalentImpedance":
        return EquivalentImpedance(
            impedance=self.impedance + other.impedance,
        )

    def parallel(
        self,
        other: "EquivalentImpedance",
    ) -> "EquivalentImpedance":
        return EquivalentImpedance(
            impedance=self.impedance.parallel(
                other.impedance
            ),
        )

    @property
    def magnitude(self) -> float:
        return self.impedance.magnitude