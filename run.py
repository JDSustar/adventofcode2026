"""Run one day, or every solved day, against your own puzzle input.

    python run.py 1      run day 1
    python run.py        run every day that has a solution

Inputs are read from inputs/dayNN.txt, which is never committed.
"""

import importlib
import sys
import time
from pathlib import Path

ROOT = Path(__file__).parent


def run_day(day: int) -> None:
    module = importlib.import_module(f"days.day{day:02d}")
    input_path = ROOT / "inputs" / f"day{day:02d}.txt"
    if not input_path.exists():
        print(f"Day {day:2d}: no input at {input_path.relative_to(ROOT)}")
        return
    text = input_path.read_text(encoding="utf-8")
    for name in ("part1", "part2"):
        solve = getattr(module, name, None)
        if solve is None:
            continue
        start = time.perf_counter()
        answer = solve(text)
        elapsed = time.perf_counter() - start
        print(f"Day {day:2d} {name}: {answer}  ({elapsed:.2f}s)")


def main() -> None:
    if len(sys.argv) > 1:
        days = [int(arg) for arg in sys.argv[1:]]
    else:
        days = sorted(int(p.stem[3:]) for p in (ROOT / "days").glob("day[0-9][0-9].py"))
    for day in days:
        run_day(day)


if __name__ == "__main__":
    main()
