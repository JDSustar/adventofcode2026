import unittest

from days.day06 import locate, parse, part1

# 10-20-30
#  |  |  |
# 40-50-60
#  |  |  |
# 70-80-90
EXAMPLE = "50-20,40,60,80\n10-20,40\n30-20,60\n70-40,80\n90-60,80\n"


class Day06Test(unittest.TestCase):
    def test_part1(self):
        self.assertEqual(part1(EXAMPLE), 50)

    def test_locate(self):
        wires = parse(EXAMPLE)
        cases = {
            "upright": ({10: 0j, 30: 2 + 0j, 40: 1j}, 2 + 2j),
            "flipped": ({10: 0j, 30: 2j, 40: 1 + 0j}, 2 + 2j),
            "tilted and stretched": ({10: 0j, 30: 4 + 2j, 40: -1 + 2j}, 2 + 6j),
        }
        for name, (known, expected) in cases.items():
            with self.subTest(name):
                self.assertAlmostEqual(locate(wires, known, 90), expected)
