from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any
from uuid import UUID, uuid4


@dataclass(slots=True)
class ElectricalComponent:
    """
    Base class for all electrical components.

    This class intentionally contains only attributes that are common to every
    electrical component. It does not implement any engineering calculations.
    """

    id: UUID = field(default_factory=uuid4)

    name: str = ""

    description: str | None = None

    metadata: dict[str, Any] = field(default_factory=dict)