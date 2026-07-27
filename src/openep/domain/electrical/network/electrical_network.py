from __future__ import annotations

from collections import deque
from dataclasses import dataclass, field

from openep.domain.electrical.distribution_board import DistributionBoard

from .network_branch import NetworkBranch
from .network_node import NetworkNode


@dataclass(slots=True)
class ElectricalNetwork:
    """
    Represents the complete electrical network of a project.

    The network contains all distribution boards and provides
    the topological representation of the electrical installation.
    """

    distribution_boards: list[DistributionBoard] = field(default_factory=list)

    nodes: list[NetworkNode] = field(default_factory=list)

    branches: list[NetworkBranch] = field(default_factory=list)

    # ------------------------------------------------------------------
    # Distribution Boards
    # ------------------------------------------------------------------

    def add_distribution_board(self, board: DistributionBoard) -> None:
        if board not in self.distribution_boards:
            self.distribution_boards.append(board)

    def remove_distribution_board(self, board: DistributionBoard) -> None:
        if board in self.distribution_boards:
            self.distribution_boards.remove(board)

    def get_distribution_board(
        self,
        name: str,
    ) -> DistributionBoard | None:
        """
        Returns a distribution board by its name.
        """
        for board in self.distribution_boards:
            if board.name == name:
                return board

        return None

    def contains_distribution_board(
        self,
        name: str,
    ) -> bool:
        """
        Returns True if a distribution board with the given
        name exists.
        """
        return self.get_distribution_board(name) is not None

    @property
    def board_count(self) -> int:
        return len(self.distribution_boards)

    # ------------------------------------------------------------------
    # Network Nodes
    # ------------------------------------------------------------------

    def add_node(self, node: NetworkNode) -> None:
        if node not in self.nodes:
            self.nodes.append(node)

    def remove_node(self, node: NetworkNode) -> None:
        if node in self.nodes:
            self.nodes.remove(node)

    def find_node(
        self,
        name: str,
    ) -> NetworkNode | None:
        """
        Returns a network node by its name.
        """
        for node in self.nodes:
            if node.name == name:
                return node

        return None

    def contains_node(
        self,
        name: str,
    ) -> bool:
        """
        Returns True if a network node with the given
        name exists.
        """
        return self.find_node(name) is not None

    def get_connected_branches(
        self,
        node: NetworkNode,
    ) -> list[NetworkBranch]:
        """
        Returns all branches connected to the given node.
        """
        return [
            branch
            for branch in self.branches
            if branch.from_node is node or branch.to_node is node
        ]

    def get_neighbor_nodes(
        self,
        node: NetworkNode,
    ) -> list[NetworkNode]:
        """
        Returns all neighbouring nodes.
        """
        neighbors: list[NetworkNode] = []

        for branch in self.get_connected_branches(node):
            if branch.from_node is node:
                neighbors.append(branch.to_node)
            else:
                neighbors.append(branch.from_node)

        return neighbors

    def get_branch(
        self,
        from_node: NetworkNode,
        to_node: NetworkNode,
    ) -> NetworkBranch | None:
        """
        Returns the branch connecting two nodes.

        Returns None if no branch exists.
        """
        for branch in self.branches:
            if (
                branch.from_node is from_node
                and branch.to_node is to_node
            ) or (
                branch.from_node is to_node
                and branch.to_node is from_node
            ):
                return branch

        return None

    def find_path(
        self,
        source: NetworkNode,
        target: NetworkNode,
    ) -> list[NetworkNode]:
        """
        Returns the shortest path between two nodes.

        If no path exists an empty list is returned.
        """

        if source is target:
            return [source]

        queue = deque([(source, [source])])

        # NetworkNode is mutable and therefore intentionally
        # not hashable. We use the object identity instead.
        visited: set[int] = {id(source)}

        while queue:
            current, path = queue.popleft()

            for neighbor in self.get_neighbor_nodes(current):

                if id(neighbor) in visited:
                    continue

                if neighbor is target:
                    return path + [neighbor]

                visited.add(id(neighbor))
                queue.append(
                    (
                        neighbor,
                        path + [neighbor],
                    )
                )

        return []

    @property
    def node_count(self) -> int:
        return len(self.nodes)

    # ------------------------------------------------------------------
    # Network Branches
    # ------------------------------------------------------------------

    def add_branch(self, branch: NetworkBranch) -> None:
        if branch not in self.branches:
            self.branches.append(branch)

    def remove_branch(self, branch: NetworkBranch) -> None:
        if branch in self.branches:
            self.branches.remove(branch)

    @property
    def branch_count(self) -> int:
        return len(self.branches)