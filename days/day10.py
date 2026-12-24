"""Day 10: Icy Expanse - https://adventofcode.com/2026/day/10"""

from functools import cache
from heapq import heappop, heappush
from itertools import combinations, product
from math import inf, prod

from shared.grid import OPPOSITE, Grid, Position
from shared.search import BreadthFirstSearch


def open_area(grid: Grid) -> BreadthFirstSearch[Position]:
    """A search over the tiles that robots can use."""
    return BreadthFirstSearch(
        lambda position: [p for p in grid.neighbors(position) if grid.cells[p] != "#"]
    )


def fewest_moves(region: str) -> int:
    """The cheapest way to give every robot its own shelter.

    Robots never cost each other extra moves. If one is in the way of another, they
    can swap destinations and the total stays the same. So this only has to pair up
    robots and shelters, using shortest paths that ignore the other robots.
    """
    grid = Grid(region)
    robots, shelters = grid.find("@"), grid.find("S")

    distances = [open_area(grid).distances(robot) for robot in robots]

    @cache
    def cheapest(robot: int, taken: int) -> float:
        """Cost of placing this robot and all later ones. Taken is a bit per shelter."""
        if robot == len(robots):
            return 0
        return min(
            (
                distances[robot].get(shelter, inf) + cheapest(robot + 1, taken | 1 << i)
                for i, shelter in enumerate(shelters)
                if not taken & 1 << i
            ),
            default=inf,
        )

    return cheapest(0, 0)


class Robot:
    """One robot in its own sealed area, with a single shelter to reach."""

    def __init__(self, grid: Grid, start: Position):
        self.start = start
        area = open_area(grid).distances(start).keys()
        robots = [p for p in area if grid.cells[p] == "@"]
        shelters = [p for p in area if grid.cells[p] == "S"]
        if len(robots) != 1 or len(shelters) != 1:
            raise ValueError("expected each robot to have its own area and shelter")
        self.shelter = shelters[0]
        # Where each tile leads for each of the four instructions, and the reverse:
        # which tiles lead to it. A blocked robot stays where it is.
        self.leads_to: dict[Position, list[Position]] = {}
        self.comes_from: dict[Position, list[list[Position]]] = {
            p: [[] for _ in OPPOSITE] for p in area
        }
        for p in area:
            steps = [Grid.step(p, direction) for direction in OPPOSITE]
            self.leads_to[p] = [step if step in area else p for step in steps]
            for i, target in enumerate(self.leads_to[p]):
                self.comes_from[target][i].append(p)


def instructions_left(robots: tuple[Robot, ...]) -> dict[tuple[Position, ...], int]:
    """Fewest broadcasts to shelter this group, from every position they could be in.

    Found by searching backwards from the finished state.
    """

    def previous(state: tuple[Position, ...]):
        for i in range(len(OPPOSITE)):
            yield from product(*(r.comes_from[p][i] for r, p in zip(robots, state)))

    finished = tuple(robot.shelter for robot in robots)
    return BreadthFirstSearch(previous).distances(finished)


def fewest_broadcasts(region: str) -> int:
    """Fewest instructions to shelter every robot when all robots obey each one.

    This is an A* search over the positions of all robots together. Sheltering
    everyone takes at least as long as sheltering any two of them, so the slowest
    pair gives a lower bound that keeps the search away from hopeless states.
    """
    grid = Grid(region)
    robots = [Robot(grid, start) for start in grid.find("@")]
    group_size = min(2, max(1, len(robots) - 1))
    bounds = [
        (group, instructions_left(tuple(robots[i] for i in group)))
        for group in combinations(range(len(robots)), group_size)
    ]

    def at_least(state: tuple[Position, ...]) -> float:
        return max(
            table.get(tuple(state[i] for i in group), inf) for group, table in bounds
        )

    start = tuple(robot.start for robot in robots)
    finished = tuple(robot.shelter for robot in robots)
    best = {start: 0}
    queue = [(at_least(start), 0, start)]  # sent is negative, to prefer deeper states
    while queue:
        _, negative_sent, state = heappop(queue)
        sent = -negative_sent
        if state == finished:
            return sent
        if sent > best[state]:
            continue  # a shorter way here was found after this was queued
        for after in zip(*(r.leads_to[p] for r, p in zip(robots, state))):
            if sent + 1 < best.get(after, inf):
                best[after] = sent + 1
                bound = at_least(after)
                if bound < inf:
                    heappush(queue, (sent + 1 + bound, -(sent + 1), after))
    raise ValueError("the robots can never all be sheltered at once")


def part1(text: str) -> int:
    """Multiply together the fewest moves needed in each region."""
    return prod(fewest_moves(region) for region in text.split("\n\n"))


def part2(text: str) -> int:
    """The same product, when every instruction is broadcast to all robots."""
    return prod(fewest_broadcasts(region) for region in text.split("\n\n"))
