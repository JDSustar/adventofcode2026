# Day 3: Foggy Forest

[Puzzle](https://adventofcode.com/2026/day/3) | [Code](../days/day03.py) | [Tests](../tests/test_day03.py)

**Approach:** store the trees as a set of positions, so checking for a tree is
instant. Two corners fix the rest of a square. Part 1 pairs up trees in the same
row and checks the two corners below them. Part 2 pairs up all trees and rotates
the side between them by a quarter turn to find the other two corners.

**The catch in part 2:** a square has four sides, so checking every pair would
count it more than once. Only one side of a square, going clockwise, points right
or right-and-down, so only that side is used.

**Wrong turns:** none. **Rejected answers:** none.
