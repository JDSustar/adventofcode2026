"""Shared: a grid of characters, addressed by (row, column)."""

Position = tuple[int, int]

UP, DOWN, LEFT, RIGHT = (-1, 0), (1, 0), (0, -1), (0, 1)
OPPOSITE = {UP: DOWN, DOWN: UP, LEFT: RIGHT, RIGHT: LEFT}


class Grid:
    def __init__(self, text: str):
        self.cells: dict[Position, str] = {
            (r, c): char
            for r, line in enumerate(text.splitlines())
            for c, char in enumerate(line)
        }

    def find(self, char: str) -> list[Position]:
        """Every position holding this character, in reading order."""
        return [position for position, cell in self.cells.items() if cell == char]

    @staticmethod
    def step(position: Position, direction: Position) -> Position:
        """The position one step away, which may be off the grid."""
        return position[0] + direction[0], position[1] + direction[1]

    def neighbors(self, position: Position) -> list[Position]:
        """The positions directly up, down, left and right that are on the grid."""
        steps = (self.step(position, direction) for direction in OPPOSITE)
        return [near for near in steps if near in self.cells]
