# Day 12: Unfathomable Workshop

[Puzzle](https://adventofcode.com/2026/day/12) | [Code](../days/day12.py) | [Tests](../tests/test_day12.py)

**The problem:** find the shortest way across a map that is 19^10 tiles wide,
which is far too big to build.

**What makes it possible:** an expanded room has many openings on every side, but
only the middle one on each side leads anywhere. All the others are dead ends. It
also joins the same sides as the original room. So a room of any size can be
described by the distances between its four middle doors.

**Approach:** measure the mundane rooms, then use those distances to measure rooms
one size bigger, and so on. Each step only looks at a 19 x 19 template, so all
eight expansions take under a second.

**A decision to review:** the puzzle never states the middle-door property. It was
found by examining the example and this input. The code checks it at every size and
raises an error if it is ever false, so it cannot quietly give a wrong answer.

**Checked before submitting:** the result matches both answers in the puzzle. It
also matches really building the map and searching it, for every size small enough
to build. The largest of those was 6,859 tiles wide.

**Part 2** has no puzzle. It is awarded for having all the other stars.

**Wrong turns:** none. **Rejected answers:** none.
