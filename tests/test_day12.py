import unittest

from days.day12 import cross_workshop, measure_mundane, parse
from shared.grid import DOWN, LEFT, RIGHT, UP

# Room T joins left and right. Room x is solid, and blocks every side. The path in
# T's template goes straight through its middle row, so it joins the same sides.
SCHEMATIC = """\
Room "T":

xxx
TTT
xxx

#.#
...
#.#


Room "x":

xxx
xxx
xxx

#.#
.#.
#.#
"""


class Day12Test(unittest.TestCase):
    def test_measure_mundane(self):
        rooms = parse(SCHEMATIC)
        open_room = measure_mundane(rooms["T"][1])
        self.assertEqual(open_room[LEFT, RIGHT], 2)
        self.assertEqual(open_room[UP, DOWN], 2)
        self.assertEqual(open_room[LEFT, UP], 2)
        self.assertEqual(measure_mundane(rooms["x"][1]), {})

    def test_straight_corridor(self):
        # The way through is a straight line, so it takes one step less than the width.
        for expansions in range(5):
            with self.subTest(expansions):
                width = 3 ** (expansions + 2)
                self.assertEqual(cross_workshop(SCHEMATIC, expansions), width - 1)

    def test_rejects_rooms_with_other_ways_through(self):
        # A template of only open rooms can be crossed anywhere, not just the middle.
        everywhere = SCHEMATIC.replace("xxx\nTTT\nxxx", "TTT\nTTT\nTTT", 1)
        with self.assertRaises(ValueError):
            cross_workshop(everywhere, 0)
