# Day 8: Word Pass

[Puzzle](https://adventofcode.com/2026/day/8) | [Code](../days/day08.py) | [Tests](../tests/test_day08.py)

**Approach:** never build the string. Every letter after the seed was copied from
an earlier position, and that position can be calculated. Step `n` adds `n`
letters, so a square root gives the step that wrote any letter. Follow the copies
back until the position is inside the seed.

**Why it is fast enough for part 2:** each jump back roughly takes the square root
of the position, so even position 100,000,000,000,000 needs only a few jumps.
Part 1 was written this way on a guess that part 2 would use a much bigger
number, so part 2 needed no new logic.

**How it is tested:** the test builds a real string the slow, literal way and
checks that every position matches. `isqrt` is used because ordinary square roots
lose precision on very large numbers.

**Wrong turns:** none. **Rejected answers:** none.
