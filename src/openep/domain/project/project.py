from __future__ import annotations

from dataclasses import dataclass, field

from openep.foundation.base.entity import Entity


@dataclass(eq=False)
class Project(Entity):
    """
    Root object of an electrical planning project.
    """

    name: str
    description: str = ""