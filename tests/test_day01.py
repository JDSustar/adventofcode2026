import unittest

from days.day01 import part1, part2

EXAMPLE = "5\n9\n5\n2\n9\n5\n7\n2\n5\n9\n2\n9\n5\n"  # 5 x5, 9 x4, 2 x3, 7 x1


class Day01Test(unittest.TestCase):
    def test_part1(self):
        self.assertEqual(part1(EXAMPLE), 5 * 9 * 2)

    def test_part2(self):
        self.assertEqual(part2(EXAMPLE), 9 * 2 * 7)
