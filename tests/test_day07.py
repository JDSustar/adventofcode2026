import unittest

from days.day07 import locate, part1, part2

EXAMPLE = """\
SHOVEL is between P and Q
Q is -4,+6 from P
UNUSED is +1,+1 from NOWHERE
P is at 100,200
"""

# Nothing says where M or N is, but both lines share them, so X must equal P.
NEEDS_TWO_EQUATIONS_AT_ONCE = """\
M is between N and P
M is between N and X
P is at 7,-3
"""


class Day07Test(unittest.TestCase):
    def test_part1(self):
        self.assertEqual(part1(EXAMPLE), "98,203")

    def test_works_backwards(self):
        self.assertEqual(locate("A is at 5,5\nA is +2,-1 from B\n", "B"), "3,6")

    def test_part2(self):
        self.assertEqual(part2(NEEDS_TWO_EQUATIONS_AT_ONCE), "7,-3")

    def test_not_enough_information(self):
        with self.assertRaises(ValueError):
            locate("A is between B and C\n", "A")
