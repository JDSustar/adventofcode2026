"""Day 8: Word Pass - https://adventofcode.com/2026/day/8"""

from math import isqrt


def letter_at(seed: str, position: int) -> str:
    """The letter at a 1-based position, found without building the long string.

    Step n adds n letters, so the string is len(seed) + n(n+1)/2 long after it.
    That says which step wrote a position, and so where the letter was copied from.
    """
    while position > len(seed):
        added = position - len(seed)
        # The smallest step with step * (step + 1) / 2 >= added.
        step = (isqrt(8 * added - 7) + 1) // 2
        offset = added - step * (step - 1) // 2  # 1 for the first letter it wrote
        # Step n copies letters n to 2n-1 in reverse, so its first letter is from 2n-1.
        position = 2 * step - offset
    return seed[position - 1]


def parse(text: str) -> tuple[str, int, int]:
    seed, start, length = (line.split(": ")[1] for line in text.splitlines())
    return seed, int(start), int(length)


def password(text: str, extra: int = 0) -> str:
    seed, start, length = parse(text)
    return "".join(letter_at(seed, start + extra + i) for i in range(length))


def part1(text: str) -> str:
    return password(text)


def part2(text: str) -> str:
    """The same password, but starting 100 trillion letters further along."""
    return password(text, extra=100_000_000_000_000)
