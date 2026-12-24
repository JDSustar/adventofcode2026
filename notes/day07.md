# Day 7: Lava Flows

[Puzzle](https://adventofcode.com/2026/day/7) | [Code](../days/day07.py) | [Tests](../tests/test_day07.py)

**Part 1, first version:** keep applying the descriptions until nothing new can be
found. That was enough to find the SHOVEL.

**Part 2:** X never gets its own description, so it has to be worked out backwards.

**Wrong turn:** the first idea was to run each description in both directions, one
location at a time. That found 348 of 874 locations, but not X. Some facts only
appear when two descriptions are combined: if M is halfway between N and P, and
also halfway between N and X, then X and P are the same place, even though nobody
knows where M or N are.

**Final approach:** each description is a linear equation, so solve them all
together with Gaussian elimination. Part 1 was then rewritten to use the same
solver, and still gives the accepted answer. Fractions keep the arithmetic exact.

**Checked before submitting:** shuffling the lines five ways gave the same answer
every time, and no two descriptions contradict each other.

**Rejected answers:** none.
