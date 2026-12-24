"""Day 5: Rhythmic Factory - https://adventofcode.com/2026/day/5"""


def press(button: str, value: int) -> int:
    """The displayed value after pressing one button."""
    if button == "oct":
        return int(f"{value:o}")
    if button == "bksp":
        return value // 10
    if button.startswith("*"):
        return value * int(button[1:])
    if button.startswith("/"):
        return value // int(button[1:])
    if "->" in button:
        old, new = button.split("->")
        return int(str(value).replace(old, new))
    return int(f"{value}{button}")  # a leading 0 disappears, as on the screen


def reachable(
    buttons: list[str], presses: int | None = None, limit: int | None = None
) -> set[int]:
    """Every value that can be shown.

    presses: the most button presses allowed, or None for any number.
    limit: the largest value the screen can show; a press that would go over it
    does nothing. Set this when presses is None, or the search may never end.
    """
    seen = frontier = {0}
    while frontier and presses != 0:
        frontier = {press(b, value) for value in frontier for b in buttons} - seen
        if limit is not None:
            frontier = {value for value in frontier if value <= limit}
        seen = seen | frontier
        if presses is not None:
            presses -= 1
    return seen


def parse(text: str) -> list[str]:
    return [button.strip("[]") for button in text.split()]


def part1(text: str) -> int:
    """Sum of every number reachable in at most three presses."""
    return sum(reachable(parse(text), 3))


def part2(text: str) -> int:
    """Sum of every number reachable when the screen has only four digits."""
    return sum(reachable(parse(text), limit=9999))
