# Day 5: Rhythmic Factory

[Puzzle](https://adventofcode.com/2026/day/5) | [Code](../days/day05.py) | [Tests](../tests/test_day05.py)

**Approach:** a breadth-first search over displayed values. Start with 0, press
every button on every new value, and keep whatever has not been seen before. Part
1 stops after three rounds. Part 2 drops values over 9999 and runs until a round
finds nothing new.

**Why dropping values is right:** on the real screen an oversized press does
nothing, which leaves a value that has already been counted.

**Wrong turns:** none. **Rejected answers:** none.
