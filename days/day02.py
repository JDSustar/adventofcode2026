"""Day 2: Fulminating Farmland - https://adventofcode.com/2026/day/2"""

from collections import Counter

COLORS = "roygbv"


def distance(current: str, target: str) -> int:
    """Distance to the next waypoint of a color; the same color is a full cycle away."""
    return (COLORS.index(target) - COLORS.index(current)) % len(COLORS) or len(COLORS)


def travel(program: str) -> int:
    """Total distance the robot covers, starting on red."""
    return sum(distance(a, b) for a, b in zip("r" + program, program))


def rearrange(program: str) -> str:
    """Reorder a program so that every move is the longest one still available."""
    remaining = Counter(program)
    current, result = "r", []
    while remaining:
        current = max(remaining, key=lambda color: distance(current, color))
        # Repeating a color is always the longest move, so use all of it at once.
        result.append(current * remaining.pop(current))
    return "".join(result)


def part1(text: str) -> int:
    return travel(text.strip())


def part2(text: str) -> int:
    return travel(rearrange(text.strip()))
