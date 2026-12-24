# Shared code

Code used by more than one day lives in `shared/`. Something moves here only
once a second day needs it, so everything in this table is really reused.

| Class | File | What it does | Used by |
|---|---|---|---|
| `Grid` | [grid.py](shared/grid.py) | Reads a grid of characters. Finds characters, takes steps, and lists a tile's neighbors. Also defines `UP`, `DOWN`, `LEFT`, `RIGHT` and `OPPOSITE`. | [3](days/day03.py), [9](days/day09.py), [10](days/day10.py), [12](days/day12.py) |
| `BreadthFirstSearch` | [search.py](shared/search.py) | Fewest steps from a start to everything reachable, on any graph where each step costs the same | [6](days/day06.py), [10](days/day10.py), [12](days/day12.py) |

Tests for the shared classes are in [tests/test_shared.py](tests/test_shared.py).

## When they were added

Both were pulled out while solving Day 10. Days 3, 6 and 9 originally had their own
versions and were switched over then. Every accepted answer was checked again
afterwards and none changed.

## Similar code that was left alone

- **Day 5** also searches outwards round by round, but it needs to stop after a
  set number of presses and ignore values that are too big. Fitting that into
  `BreadthFirstSearch` would complicate the class for one user.
- **Days 10 and 12** both use a priority queue to find shortest paths, but in
  different ways. Day 10 is an A* search that stops at one goal and needs a lower
  bound. Day 12 measures the distance to everything and has no goal.
