# Day 2: Fulminating Farmland

[Puzzle](https://adventofcode.com/2026/day/2) | [Code](../days/day02.py) | [Tests](../tests/test_day02.py)

**Approach:** the waypoints repeat every six colors, so a move is just the
difference between two color positions, modulo 6. The one catch is that the same
color again is distance 6, not 0. For part 2, keep choosing the remaining color
that is farthest away. Repeating a color is always the longest move (6), so once
the robot reaches a color it uses all of that color before moving on.

**Wrong turns:** none. **Rejected answers:** none.
