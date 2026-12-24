"""Day 3: Foggy Forest - https://adventofcode.com/2026/day/3"""

from collections import defaultdict
from itertools import combinations


def parse(text: str) -> set[tuple[int, int]]:
    """Positions of all trees as (row, column)."""
    return {
        (r, c)
        for r, line in enumerate(text.splitlines())
        for c, char in enumerate(line)
        if char == "#"
    }


def part1(text: str) -> int:
    """Count grid-aligned squares with a tree on all four corners."""
    trees = parse(text)
    columns_by_row = defaultdict(list)
    for r, c in sorted(trees):
        columns_by_row[r].append(c)
    # Every pair of trees in a row is a possible top edge; look for the bottom edge.
    return sum(
        (r + right - left, left) in trees and (r + right - left, right) in trees
        for r, columns in columns_by_row.items()
        for left, right in combinations(columns, 2)
    )


def part2(text: str) -> int:
    """Count squares at any rotation."""
    trees = parse(text)
    count = 0
    for r1, c1 in trees:
        for r2, c2 in trees:
            dr, dc = r2 - r1, c2 - c1
            # Going clockwise, exactly one side of any square heads right, or right
            # and down. Using only that side counts each square once.
            if dr >= 0 and dc > 0:
                # Turning the side a quarter turn clockwise gives (dc, -dr).
                if (r1 + dc, c1 - dr) in trees and (r2 + dc, c2 - dr) in trees:
                    count += 1
    return count
