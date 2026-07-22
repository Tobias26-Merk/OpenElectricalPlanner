from __future__ import annotations

from dataclasses import dataclass, field

from openep.foundation.identifiers.entity_id import EntityId


@dataclass(eq=False)
class Entity:
    """
    Base class for all domain entities.

    Two entities are equal if they share the same EntityId.
    """

    id: EntityId = field(default_factory=EntityId.new, init=False)

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Entity):
            return NotImplemented
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)