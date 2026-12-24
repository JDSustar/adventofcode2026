# Day 1: Dusty Shed

[Puzzle](https://adventofcode.com/2026/day/1) | [Code](../days/day01.py) | [Tests](../tests/test_day01.py)

**Approach:** count how often each ID appears with `Counter`, then multiply the
three most common (part 1) or three least common (part 2).

**Checked before submitting:** whether the counts tied at the cut-off, since a tie
would make "the top three" ambiguous. This input has no tie at either end.

**Wrong turns:** none. **Rejected answers:** none.
