# Day 11: Sprawling Warehouse

[Puzzle](https://adventofcode.com/2026/day/11) | [Code](../days/day11.py) | [Tests](../tests/test_day11.py)

**Part 1:** read each line into an `Instruction` and run them in order.

**Part 2:** count every integer that the program turns into 2026. There are far too
many integers to try, and working backwards can double the candidates at each step.

**The idea:** run the program on all integers at once. Keep a list of ranges, each
with a count of how many starting values are now on every number in that range. It
begins as one range covering everything, with a count of 1. An instruction moves or
mirrors the part of each range that meets its condition, and where ranges then
overlap, their counts add up. At the end, look up the count for 2026.

**Why it stays fast:** each instruction adds only a few new range edges. This
input's 161 instructions never needed more than 118 ranges.

**Checked before submitting:** 7,200 comparisons with brute force on small random
programs, as well as the puzzle's example.

**Wrong turns:** none. **Rejected answers:** none.
