import unittest

from days.day03 import part1, part2


class Day03Test(unittest.TestCase):
    def test_part1_full_grid(self):
        # 3x3 of trees: four 1-wide squares and one 2-wide square.
        self.assertEqual(part1("###\n###\n###\n"), 5)

    def test_part1_ignores_rectangles(self):
        self.assertEqual(part1("#.#\n#.#\n"), 0)

    def test_part2_full_grid(self):
        # The five aligned squares plus the diamond joining the middle of each side.
        self.assertEqual(part2("###\n###\n###\n"), 6)

    def test_part2_tilted_square(self):
        self.assertEqual(part2(".#..\n...#\n#...\n..#.\n"), 1)
