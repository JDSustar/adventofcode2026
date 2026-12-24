"""Day 11: Sprawling Warehouse - https://adventofcode.com/2026/day/11"""

import re
from collections import Counter
from dataclasses import dataclass
from itertools import pairwise
from math import inf


@dataclass(frozen=True)
class Instruction:
    """acc = sign * acc + amount, but only when above < acc < below."""

    sign: int
    amount: int
    above: float = -inf
    below: float = inf

    def run(self, acc: int) -> int:
        return self.sign * acc + self.amount if self.above < acc < self.below else acc


LINE = re.compile(
    r"acc = (?:acc \+ (?P<add>-?\d+)|(?P<subtract_from>-?\d+) - acc)"
    r"(?: if acc (?P<compare>[<>]) (?P<limit>-?\d+))?"
)


def parse_line(line: str) -> Instruction:
    match = LINE.fullmatch(line)
    if not match:
        raise ValueError(f"cannot read: {line}")
    if match["add"]:
        sign, amount = 1, int(match["add"])
    else:
        sign, amount = -1, int(match["subtract_from"])
    if match["compare"] == "<":
        return Instruction(sign, amount, below=int(match["limit"]))
    if match["compare"] == ">":
        return Instruction(sign, amount, above=int(match["limit"]))
    return Instruction(sign, amount)


def parse(text: str) -> list[Instruction]:
    return [parse_line(line) for line in text.splitlines()]


def locate(program: list[Instruction], item: int) -> int:
    """Run the whole program on one item number."""
    for instruction in program:
        item = instruction.run(item)
    return item


def part1(text: str) -> int:
    return locate(parse(text), 2026)


# How many starting values have ended up on each number from first to last (inclusive).
Range = tuple[float, float, int]


def add_up(ranges: list[Range]) -> list[Range]:
    """Combine overlapping ranges into separate ones, adding their counts."""
    changes = Counter()
    for first, last, count in ranges:
        changes[first] += count
        changes[last + 1] -= count
    result, total = [], 0
    edges = sorted(edge for edge, change in changes.items() if change)
    for edge, next_edge in pairwise(edges):
        total += changes[edge]
        if total:
            result.append((edge, next_edge - 1, total))
    return result


def run_on_ranges(instruction: Instruction, ranges: list[Range]) -> list[Range]:
    """Run one instruction on every number in every range at once."""
    result = []
    low, high = instruction.above + 1, instruction.below - 1
    for first, last, count in ranges:
        # The parts on either side of the condition stay where they are.
        result.append((first, min(last, low - 1), count))
        result.append((max(first, high + 1), last, count))
        # The part that meets the condition moves, and may also turn around.
        ends = max(first, low), min(last, high)
        if ends[0] <= ends[1]:
            moved = sorted(instruction.sign * end + instruction.amount for end in ends)
            result.append((moved[0], moved[1], count))
    return add_up([r for r in result if r[0] <= r[1]])


def count_locations(program: list[Instruction], item: int) -> int:
    """How many of all the integers the program turns into this item number."""
    ranges: list[Range] = [(-inf, inf, 1)]
    for instruction in program:
        ranges = run_on_ranges(instruction, ranges)
    return sum(count for first, last, count in ranges if first <= item <= last)


def part2(text: str) -> int:
    return count_locations(parse(text), 2026)
