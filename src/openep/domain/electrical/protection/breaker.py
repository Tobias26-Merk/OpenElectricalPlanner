from __future__ import annotations

from dataclasses import dataclass

from openep.domain.electrical.protection.breaker_characteristic import (
    BreakerCharacteristic,
)
from openep.domain.electrical.protection.pole_count import PoleCount
from openep.domain.electrical.value_objects import Current
from openep.foundation.base.entity import Entity
from openep.foundation.identifiers.entity_id import EntityId


@dataclass(eq=False)
class Breaker(Entity):
    """
    Represents a miniature circuit breaker (MCB).
    """

    id: EntityId
    name: str
    rated_current: Current
    characteristic: BreakerCharacteristic
    poles: PoleCount

    @property
    def is_single_phase(self) -> bool:
        return self.poles == PoleCount.ONE

    @property
    def is_three_phase(self) -> bool:
        return self.poles == PoleCount.THREE

    @property
    def designation(self) -> str:
        """
        Returns the standard designation used on electrical drawings.
        Example:
            B16
            C32
            D63
        """
        return (
            f"{self.characteristic.value}"
            f"{self.rated_current.amperes:g}"
        )

    def __str__(self) -> str:
        return (
            f"{self.designation} "
            f"{self.poles.value}-pole"
        )