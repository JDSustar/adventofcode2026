import unittest

from days.day11 import count_locations, locate, parse

PROGRAM = """\
acc = acc + -5
acc = 20 - acc if acc > 7
acc = acc + 100 if acc < 0
"""


class Day11Test(unittest.TestCase):
    def test_locate(self):
        program = parse(PROGRAM)
        # 12 becomes 7, which is not above 7, so only the first line changes it.
        for item, location in {12: 7, 13: 12, 40: 85, 2: 97}.items():
            with self.subTest(item):
                self.assertEqual(locate(program, item), location)

    def test_count_locations(self):
        program = parse(PROGRAM)
        # No starting value outside this range can end up between -50 and 150.
        locations = [locate(program, item) for item in range(-500, 500)]
        for item in range(-50, 150):
            with self.subTest(item):
                self.assertEqual(count_locations(program, item), locations.count(item))
