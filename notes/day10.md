# Day 10: Icy Expanse

[Puzzle](https://adventofcode.com/2026/day/10) | [Code](../days/day10.py) | [Tests](../tests/test_day10.py)

**Part 1:** find the shortest path from every robot to every shelter, then the
cheapest way to pair them up. Robots can block each other, but that never costs
extra: if one is in the way, the two swap destinations and the total is the same.
The pairing tries robots one at a time and remembers the best result for each set
of shelters already taken.

**Part 2:** every instruction moves all robots, so the search has to follow all
their positions together. Plain breadth-first search solved four of the five
regions in seconds. The region with 12 robots has up to 6 x 10^14 combinations and
ran out of time.

**The idea that fixed it:** sheltering all the robots takes at least as long as
sheltering any two of them. The exact answer for every pair is quick to work out by
searching backwards from the shelters. The slowest pair then gives a lower bound,
which lets an A* search skip hopeless states. All five regions now take about half
a second in total.

**An assumption to review:** in part 2, each robot must be in its own sealed area
with one shelter. That is true of this input and all the examples, and the code
raises an error if it is not. It means robots never collide in part 2.

**Checked before submitting:** the four regions that plain search could solve gave
the same results. The two methods also agreed on 600 random small mazes, including
218 with no solution.

**Wrong turns:** plain search for part 2, as above. A maze made up for the tests
also turned out to have no solution, and was replaced. **Rejected answers:** none.
