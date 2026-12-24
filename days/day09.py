"""Day 9: Peaceful Parlor - https://adventofcode.com/2026/day/9"""

from collections import deque

Position = tuple[int, int]

UP, DOWN, LEFT, RIGHT = (-1, 0), (1, 0), (0, -1), (0, 1)
OPPOSITE = {UP: DOWN, DOWN: UP, LEFT: RIGHT, RIGHT: LEFT}

# The directions each tile connects to, and how long a trace takes to print.
CONNECTS = {
    "#": set(),
    "|": {UP, DOWN},
    "-": {LEFT, RIGHT},
    "F": {DOWN, RIGHT},
    "7": {DOWN, LEFT},
    "L": {UP, RIGHT},
    "J": {UP, LEFT},
}
PRINT_TIME = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
DAMAGED = "."


class Board:
    """The shapes each tile could still be. Each deduction rules some of them out."""

    def __init__(self, text: str):
        self.options = {
            (r, c): set(PRINT_TIME) if char == DAMAGED else {char}
            for r, line in enumerate(text.splitlines())
            for c, char in enumerate(line)
        }
        self.queue = deque(self.options)  # tiles to check against their neighbors

    def may_connect(self, position: Position, side: Position) -> set[bool]:
        """Whether a tile connects on one side: {True}, {False}, or both if unknown."""
        # Off the board counts as an obstruction: nothing connects to it.
        shapes = self.options.get(position, {"#"})
        return {side in CONNECTS[shape] for shape in shapes}

    def restrict(self, position: Position, side: Position, connects: set[bool]) -> None:
        """Keep only the shapes whose connection on this side is allowed."""
        shapes = self.options[position]
        allowed = {shape for shape in shapes if (side in CONNECTS[shape]) in connects}
        if allowed != shapes:
            self.options[position] = allowed
            self.queue.extend(
                near for d in OPPOSITE if (near := step(position, d)) in self.options
            )

    def match_neighbors(self) -> None:
        """Rule out shapes that disagree with a neighbor, until nothing changes."""
        while self.queue:
            position = self.queue.popleft()
            for side, opposite in OPPOSITE.items():
                neighbor = step(position, side)
                self.restrict(position, side, self.may_connect(neighbor, opposite))

    def forbid_small_loops(self) -> bool:
        """Rule out connections that would join a path to itself.

        Every trace belongs to one big loop, so closing a path early is never right.
        Returns whether anything was ruled out.
        """
        path_of = {p: p for p, shapes in self.options.items() if shapes != {"#"}}

        def path(position: Position) -> Position:
            """The tile that represents the whole path this tile is on."""
            while path_of[position] != position:
                path_of[position] = path_of[path_of[position]]
                position = path_of[position]
            return position

        undecided = []
        for position in path_of:
            for side in (DOWN, RIGHT):  # looks at each pair of tiles once
                connects = self.may_connect(position, side)
                if connects == {True}:
                    path_of[path(position)] = path(step(position, side))
                elif len(connects) == 2:
                    undecided.append((position, side))
        small_loops = [
            (position, side)
            for position, side in undecided
            if path(position) == path(step(position, side))
        ]
        for position, side in small_loops:
            self.restrict(position, side, {False})
        return bool(small_loops)

    def tiles(self) -> dict[Position, str]:
        """Every tile that is known or has been deduced."""
        return {p: min(shapes) for p, shapes in self.options.items() if len(shapes) == 1}


def step(position: Position, side: Position) -> Position:
    return position[0] + side[0], position[1] + side[1]


def total_print_time(tiles: dict[Position, str]) -> int:
    return sum(
        PRINT_TIME[shape] * (1 + r + 1000 * c)
        for (r, c), shape in tiles.items()
        if shape != "#"
    )


def part1(text: str) -> int:
    """Print time of every trace that is known or can be deduced from its neighbors."""
    board = Board(text)
    board.match_neighbors()
    return total_print_time(board.tiles())


def part2(text: str) -> int:
    """Print time of the whole board, when all traces form a single loop."""
    board = Board(text)
    board.match_neighbors()
    while board.forbid_small_loops():
        board.match_neighbors()
    tiles = board.tiles()
    if len(tiles) != len(board.options):
        raise ValueError("these rules alone do not settle every tile")
    return total_print_time(tiles)
