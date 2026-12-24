"""Day 4: Perilous Pier - https://adventofcode.com/2026/day/4"""

UNKNOWN = "?"


def repeats_every(barcode: str, length: int) -> bool:
    """Can a pattern of this length, repeated, produce every known color?"""
    return all(
        len(set(barcode[start::length]) - {UNKNOWN}) <= 1 for start in range(length)
    )


def shortest_pattern(barcode: str) -> int:
    return next(n for n in range(1, len(barcode) + 1) if repeats_every(barcode, n))


def part1(text: str) -> int:
    """Total instructions needed to reprint every barcode."""
    return sum(shortest_pattern(barcode) for barcode in text.split())


def part2(text: str) -> int:
    """Instructions needed when the whole list is really one long barcode."""
    return shortest_pattern("".join(text.split()))
