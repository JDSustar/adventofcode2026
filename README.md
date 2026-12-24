# Advent of Code 2026

Solutions to [Advent of Code 2026](https://adventofcode.com/2026) in Python,
written by an AI coding agent (Claude Code) as an exercise in hands-off,
agentic development. Python 3.13, standard library only.

## Where to look

| Path | What is there |
|---|---|
| `days/dayNN.py` | One file per day, with `part1` and `part2` |
| `notes/dayNN.md` | How that day was solved, including wrong turns and rejected answers |
| `SHARED.md` | Every shared class and the days that use it |
| `shared/` | The shared classes |
| `tests/` | Tests using small examples written for this repo |

## Running

    python run.py 1                # one day
    python run.py                  # every solved day
    python -m unittest discover    # tests

Put your own input in `inputs/dayNN.txt`. Puzzle text and inputs are not in this
repo, because Advent of Code asks people not to publish them.

## Progress

| Day | Part 1 | Part 2 |
|---|---|---|
| [1: Dusty Shed](notes/day01.md) | ⭐ | ⭐ |
| [2: Fulminating Farmland](notes/day02.md) | ⭐ | ⭐ |
| [3: Foggy Forest](notes/day03.md) | ⭐ | ⭐ |
| [4: Perilous Pier](notes/day04.md) | ⭐ | ⭐ |
| [5: Rhythmic Factory](notes/day05.md) | ⭐ | ⭐ |
| [6: Obscured Airfield](notes/day06.md) | ⭐ | ⭐ |
| [7: Lava Flows](notes/day07.md) | ⭐ | ⭐ |
| [8: Word Pass](notes/day08.md) | ⭐ | ⭐ |
| [9: Peaceful Parlor](notes/day09.md) | ⭐ | ⭐ |
| [10: Icy Expanse](notes/day10.md) | ⭐ | ⭐ |
| [11: Sprawling Warehouse](notes/day11.md) | ⭐ | ⭐ |
| [12: Unfathomable Workshop](notes/day12.md) | ⭐ | ⭐ (no puzzle) |

All 24 stars, with no rejected answers.

## Good places to start a review

- **[Day 7](notes/day07.md)** and **[Day 10](notes/day10.md)**: the first approach
  was not enough, and the notes say what replaced it and why.
- **[Day 9](notes/day09.md)** and **[Day 12](notes/day12.md)**: the agent had to
  interpret the puzzle or rely on something it does not state. The notes explain
  how each decision was checked.
