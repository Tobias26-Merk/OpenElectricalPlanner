from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(slots=True)
class NetworkNode:
    """
    Represents a node inside the electrical network.
    """

    name: str

    components: list[object] = field(default_factory=list)

    children: tuple["NetworkNode", ...] = field(default_factory=tuple)

    def __post_init__(self) -> None:
        if not self.name.strip():
            raise ValueError("Network node name must not be empty.")

    def add_component(self, component: object) -> None:
        if component not in self.components:
            self.components.append(component)

    def remove_component(self, component: object) -> None:
        if component in self.components:
            self.components.remove(component)

    def add_child(self, child: "NetworkNode") -> "NetworkNode":
        if child not in self.children:
            self.children = self.children + (child,)
        return self

    def __str__(self) -> str:
        return self.name