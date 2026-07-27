from __future__ import annotations

from dataclasses import dataclass, field
from uuid import UUID, uuid4

from openep.domain.electrical.components import ElectricalComponent


@dataclass(slots=True)
class ElectricalCable(ElectricalComponent):
    """
    Represents a physical electrical cable.

    The class intentionally stores only engineering input
    parameters. Electrical properties such as resistance or
    impedance are calculated from these values.
    """

    id: UUID = field(default_factory=uuid4)

    # geometric

    length: float = 0.0

    cross_section: float | None = None

    # material

    material: str = "Cu"

    installation_method: str | None = None

    # electrical

    reactance_per_km: float = 0.08

    resistivity: float = 0.0178

    # ------------------------------------------------------------------
    # Status
    # ------------------------------------------------------------------

    def is_sized(self) -> bool:
        return self.cross_section is not None

    # ------------------------------------------------------------------
    # Engineering
    # ------------------------------------------------------------------

    @property
    def resistance(self) -> float:
        """
        DC conductor resistance in Ohm.

        R = ρ * l / A
        """

        if not self.is_sized():
            return 0.0

        return (
            self.resistivity
            * self.length
            / self.cross_section
        )

    @property
    def reactance(self) -> float:
        """
        Approximate inductive reactance.

        Default value:
        0.08 Ω/km
        """

        return (
            self.reactance_per_km
            * self.length
            / 1000.0
        )

    @property
    def impedance(self) -> float:
        """
        Simplified impedance magnitude.
        """

        r = self.resistance
        x = self.reactance

        return (r * r + x * x) ** 0.5