# Day 9: Peaceful Parlor

[Puzzle](https://adventofcode.com/2026/day/9) | [Code](../days/day09.py) | [Tests](../tests/test_day09.py)

**Part 1:** every damaged tile starts with all six shapes. A shape is ruled out if
it disagrees with a neighbor about whether they connect. Each change can affect
the tiles around it, so those go back in the queue until nothing changes.

**A decision to review:** "as many traces as you can deduce" is open to
interpretation. A throwaway exact solver, which considers the whole board at once,
could deduce more tiles than neighbor-by-neighbor reasoning (17,353 against 17,093
on this input). The puzzle's own example settles it: only the neighbor-by-neighbor
version gives the expected total, so that is what part 1 uses.

**Part 2:** all traces must form one loop, which adds one more rule. If two ends of
the same path are next to each other, joining them would close a loop too early,
so that connection is ruled out. Alternating the two rules settles every tile.
No guessing or backtracking was needed, and the code raises an error if a board
ever does need it.

**Checked before submitting:** walking along the repaired traces visits all 19,002
of them and returns to the start, so it really is a single loop.

**Wrong turns:** none. **Rejected answers:** none.
