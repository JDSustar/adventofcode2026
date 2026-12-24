"""Shared: breadth-first search, for shortest paths where every step costs the same."""

from collections import deque
from collections.abc import Callable, Hashable, Iterable


class BreadthFirstSearch[Node: Hashable]:
    """Searches any graph, given a function that lists the neighbors of a node."""

    def __init__(self, neighbors: Callable[[Node], Iterable[Node]]):
        self.neighbors = neighbors

    def distances(self, start: Node) -> dict[Node, int]:
        """The fewest steps from the start to every node that can be reached."""
        found = {start: 0}
        queue = deque([start])
        while queue:
            node = queue.popleft()
            for near in self.neighbors(node):
                if near not in found:
                    found[near] = found[node] + 1
                    queue.append(near)
        return found
