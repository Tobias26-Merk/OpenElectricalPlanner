"""
Entity identifier used throughout OpenElectricalPlanner.

Every entity in the domain owns exactly one immutable EntityId.
"""

from __future__ import annotations

from dataclasses import dataclass
from uuid import UUID, uuid4


@dataclass(frozen=True, slots=True)
class EntityId:
    """Immutable identifier for domain entities."""

    value: UUID

    @classmethod
    def new(cls) -> "EntityId":
        """Create a new random EntityId."""
        return cls(uuid4())

    @classmethod
    def from_string(cls, value: str) -> "EntityId":
        """Create an EntityId from its string representation."""
        return cls(UUID(value))

    def __str__(self) -> str:
        """Return the identifier as a string."""
        return str(self.value)