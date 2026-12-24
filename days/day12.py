"""Day 12: Unfathomable Workshop - https://adventofcode.com/2026/day/12

The full map is far too big to build. What makes this possible is that however
often a room is expanded, only the middle opening on each side leads anywhere. So a
room of any size is described by the distances between its (up to) four middle
doors, and those can be worked out from the rooms one size smaller.
"""

from heapq import heappop, heappush
from math import inf

from shared.grid import LEFT, OPPOSITE, RIGHT, Grid, Position
from shared.search import BreadthFirstSearch

# Steps from the door on one side of a room to the door on another, staying inside.
# Doors that are not joined are left out.
Doors = dict[tuple[Position, Position], int]
# One door of one room in a template: the room's position, and the side it is on.
Door = tuple[Position, Position]


def parse(text: str) -> dict[str, tuple[Grid, Grid]]:
    """Each room's recursive and mundane diagrams, by room name."""
    rooms = {}
    for block in text.strip().split("\n\n\n"):
        title, recursive, mundane = block.split("\n\n")
        rooms[title.split('"')[1]] = Grid(recursive), Grid(mundane)
    return rooms


def outer_openings(size: int) -> list[Door]:
    """Every side of a square grid's tiles that faces out of the grid."""
    last = size - 1
    return [
        ((r, c), side)
        for side in OPPOSITE
        for r in range(size)
        for c in range(size)
        if not (0 <= r + side[0] <= last and 0 <= c + side[1] <= last)
    ]


def size_of(grid: Grid) -> int:
    return max(row for row, _ in grid.cells) + 1


def is_middle(position: Position, size: int) -> bool:
    return size // 2 in position


def measure_mundane(room: Grid) -> Doors:
    """Distances between the doors of a single room of walls and empty space."""
    size = size_of(room)
    search = BreadthFirstSearch(
        lambda position: [p for p in room.neighbors(position) if room.cells[p] == "."]
    )
    doors = {}
    for position, side in outer_openings(size):
        if room.cells[position] == ".":
            if side in doors or not is_middle(position, size):
                raise ValueError("expected one door in the middle of each side")
            doors[side] = position
    result = {}
    for start, position in doors.items():
        distances = search.distances(position)
        for end, other in doors.items():
            if start != end and other in distances:
                result[start, end] = distances[other]
    return result


def walk(template: Grid, smaller: dict[str, Doors], start: Door) -> dict[Door, int]:
    """Fewest steps from one door to all others in a template of smaller rooms."""
    best = {start: 0}
    queue = [(0, start)]
    while queue:
        steps, door = heappop(queue)
        if steps > best[door]:
            continue
        position, side = door
        inside = smaller[template.cells[position]]
        options = [
            (steps + inside[side, other], (position, other))
            for other in OPPOSITE
            if (side, other) in inside
        ]
        next_room = Grid.step(position, side)
        if next_room in template.cells:
            options.append((steps + 1, (next_room, OPPOSITE[side])))
        for total, reached in options:
            if total < best.get(reached, inf):
                best[reached] = total
                heappush(queue, (total, reached))
    return best


def measure_expanded(template: Grid, smaller: dict[str, Doors]) -> Doors:
    """Distances between the middle doors of a room built from smaller rooms."""
    size = size_of(template)
    openings = outer_openings(size)
    result = {}
    for start in openings:
        distances = walk(template, smaller, start)
        for end in openings:
            if end == start or end not in distances:
                continue
            if not (is_middle(start[0], size) and is_middle(end[0], size)):
                raise ValueError("an opening that is not in the middle leads somewhere")
            result[start[1], end[1]] = distances[end]
    return result


def cross_workshop(text: str, expansions: int) -> int:
    """Fewest steps from the left of room T to the right after some expansions."""
    rooms = parse(text)
    doors = {name: measure_mundane(mundane) for name, (_, mundane) in rooms.items()}
    # Even with no expansions, room T is a template filled with mundane rooms.
    for _ in range(expansions):
        doors = {
            name: measure_expanded(template, doors)
            for name, (template, _) in rooms.items()
        }
    return measure_expanded(rooms["T"][0], doors)[LEFT, RIGHT]


def part1(text: str) -> int:
    return cross_workshop(text, expansions=8)
