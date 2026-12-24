import unittest

from days.day02 import part1, part2, rearrange


class Day02Test(unittest.TestCase):
    def test_part1_same_color_is_a_full_cycle(self):
        self.assertEqual(part1("rr"), 12)

    def test_part1_wraps_around(self):
        self.assertEqual(part1("yo"), 2 + 5)

    def test_rearrange_takes_the_longest_move_first(self):
        self.assertEqual(rearrange("ogvo"), "vgoo")

    def test_part2(self):
        self.assertEqual(part2("ogvo"), 5 + 4 + 4 + 6)
