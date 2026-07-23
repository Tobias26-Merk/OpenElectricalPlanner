from __future__ import annotations

from openep.domain.electrical.value_objects import (
    Current,
    CurrentType,
    ElectricalRating,
    Frequency,
    PhaseCount,
    Voltage,
)


class OutletCatalog:
    """
    Standard electrical outlet ratings.
    """

    @staticmethod
    def schuko() -> ElectricalRating:
        return ElectricalRating(
            voltage=Voltage.from_volts(230),
            current=Current.from_amperes(16),
            frequency=Frequency.from_hertz(50),
            phases=PhaseCount.SINGLE,
            current_type=CurrentType.AC,
        )

    @staticmethod
    def cee16_5p() -> ElectricalRating:
        return ElectricalRating(
            voltage=Voltage.from_volts(400),
            current=Current.from_amperes(16),
            frequency=Frequency.from_hertz(50),
            phases=PhaseCount.THREE,
            current_type=CurrentType.AC,
        )

    @staticmethod
    def cee32_5p() -> ElectricalRating:
        return ElectricalRating(
            voltage=Voltage.from_volts(400),
            current=Current.from_amperes(32),
            frequency=Frequency.from_hertz(50),
            phases=PhaseCount.THREE,
            current_type=CurrentType.AC,
        )