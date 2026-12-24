import unittest

from days.day04 import part1, part2, shortest_pattern


class Day04Test(unittest.TestCase):
    def test_shortest_pattern(self):
        cases = {"gbgbg": 2, "?????": 1, "r?r?y": 3, "roygb": 5}
        for barcode, expected in cases.items():
            with self.subTest(barcode):
                self.assertEqual(shortest_pattern(barcode), expected)

    def test_part1(self):
        self.assertEqual(part1("gbgbg\n?????\n"), 3)

    def test_part2_joins_the_lines(self):
        # r?gr?g needs 3, although each line needs at most 2 on its own.
        self.assertEqual(part2("r?\ngr\n?g\n"), 3)
