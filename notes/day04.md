# Day 4: Perilous Pier

[Puzzle](https://adventofcode.com/2026/day/4) | [Code](../days/day04.py) | [Tests](../tests/test_day04.py)

**Approach:** if the printer repeats a pattern of length `n`, then positions `n`
apart must show the same color. So try each length from 1 up and take the first
where no group of positions contains two different known colors. Unknown colors
fit anything.

**Part 2** joins the list into one barcode of about 20,000 characters. That looked
like it might need a faster method, but wrong lengths hit a conflict almost
immediately, so the part 1 function solves it unchanged in well under a second.

**Wrong turns:** none. **Rejected answers:** none.
