"""Day 1: Dusty Shed - https://adventofcode.com/2026/day/1"""

from collections import Counter
from math import prod


def parse(text: str) -> list[int]:
    return [int(line) for line in text.split()]


def part1(text: str) -> int:
    """Multiply together the three IDs that appear most often."""
    return prod(id_ for id_, _ in Counter(parse(text)).most_common(3))


def part2(text: str) -> int:
    """Multiply together the three IDs that appear least often."""
    return prod(id_ for id_, _ in Counter(parse(text)).most_common()[-3:])
