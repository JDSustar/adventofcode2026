# Day 6: Obscured Airfield

[Puzzle](https://adventofcode.com/2026/day/6) | [Code](../days/day06.py) | [Tests](../tests/test_day06.py)

**Part 1:** the four corners are the only lights with two connections. A
breadth-first search from each corner gives every light's distance to it, and the
middle is the only light equally far from all four.

**Part 2:** distances from two neighboring corners are enough to work out every
light's x and y. That gives a grid in some arbitrary orientation. Treating
positions as complex numbers, turning, scaling and moving the grid is just
`turn * z + shift`. Two known lights fix those two numbers, and the third shows
whether the grid must be flipped first.

**A decision to review:** the puzzle never says the final grid is upright or that
the lights are 1 apart, so the code allows any rotation and spacing. This input
turned out to need only a flip or quarter turns, so trying the 8 orientations
would also have worked.

**Wrong turns:** none. **Rejected answers:** none.
