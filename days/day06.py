"""Day 6: Obscured Airfield - https://adventofcode.com/2026/day/6"""

from collections import defaultdict, deque

Wires = dict[int, set[int]]


def parse(text: str) -> Wires:
    """Every light's neighbors, recorded in both directions."""
    wires = defaultdict(set)
    for line in text.split():
        light, others = line.split("-")
        for other in others.split(","):
            wires[int(light)].add(int(other))
            wires[int(other)].add(int(light))
    return dict(wires)


def distances(wires: Wires, start: int) -> dict[int, int]:
    """Number of wires between the start and every light."""
    found = {start: 0}
    queue = deque([start])
    while queue:
        light = queue.popleft()
        for other in wires[light] - found.keys():
            found[other] = found[light] + 1
            queue.append(other)
    return found


def part1(text: str) -> int:
    """The light in the middle: the only one equally far from all four corners."""
    wires = parse(text)
    corners = [light for light, others in wires.items() if len(others) == 2]
    from_corners = [distances(wires, corner) for corner in corners]
    [middle] = [
        light for light in wires if len({found[light] for found in from_corners}) == 1
    ]
    return middle


def unfold(wires: Wires) -> dict[int, complex]:
    """Lay the lights out on a grid, with one corner at 0. The orientation is arbitrary."""
    corners = [light for light, others in wires.items() if len(others) == 2]
    from_a = distances(wires, corners[0])
    # The opposite corner is the farthest one, so the nearest is along an edge.
    corner_b = min(corners[1:], key=from_a.__getitem__)
    from_b = distances(wires, corner_b)
    width = from_a[corner_b]
    # With a at (0, 0) and b at (width, 0): from_a = x + y and from_b = width - x + y.
    return {
        light: complex(
            (from_a[light] - from_b[light] + width) / 2,
            (from_a[light] + from_b[light] - width) / 2,
        )
        for light in wires
    }


def locate(wires: Wires, known: dict[int, complex], target: int) -> complex:
    """Where the target ends up once three known lights are in place.

    As complex numbers, turning, scaling and moving the grid is z -> turn * z + shift.
    Two known lights fix turn and shift. The third shows whether to flip the grid first.
    """
    grid = unfold(wires)
    flipped = {light: z.conjugate() for light, z in grid.items()}
    a, b, c = known
    for layout in (grid, flipped):
        turn = (known[b] - known[a]) / (layout[b] - layout[a])
        shift = known[a] - turn * layout[a]
        if abs(turn * layout[c] + shift - known[c]) < 1e-6:
            return turn * layout[target] + shift
    raise ValueError("the known positions do not fit this grid")


def part2(text: str) -> str:
    """Coordinates of light 2026 once the grid is oriented correctly."""
    position = locate(parse(text), {1: 47 + 30j, 2: 29 + 59j, 3: 56 + 35j}, 2026)
    return f"{round(position.real)},{round(position.imag)}"
