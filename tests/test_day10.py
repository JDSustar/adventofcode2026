import unittest

from days.day10 import fewest_broadcasts, fewest_moves, part1, part2
from shared.grid import OPPOSITE, Grid

# The nearest shelter to both robots is the middle one, but only one can have it.
SHARED_FAVORITE = """\
#########
#@.S.@..#
#.#####.#
#......S#
#########
"""
# The left robot has to go past the right one, or swap destinations with it.
IN_THE_WAY = """\
#######
#@.@SS#
#######
"""
# The right robot needs one more step. The wall holds the left one in its shelter.
WALL_HOLDS_ONE = """\
##########
#@.S#@..S#
##########
"""
THREE_MAZES = """\
################
#@...#@.S#@...##
#.##.#.#.#.#####
#..S.#...#...S##
################
"""
# The left robot is always one side of its shelter when the right one reaches its own.
NEVER_TOGETHER = """\
###########
#@S.#@...S#
###########
"""


def try_everything(region: str) -> int:
    """The slow way: follow every instruction from every state, one step at a time.

    Only for regions that can be solved, as it would never stop otherwise.
    """
    grid = Grid(region)
    states, steps = {tuple(grid.find("@"))}, 0
    while not any(all(grid.cells[p] == "S" for p in state) for state in states):
        states = {
            tuple(
                near if grid.cells[near := Grid.step(p, d)] != "#" else p for p in state
            )
            for state in states
            for d in OPPOSITE
        }
        steps += 1
    return steps


class Day10Test(unittest.TestCase):
    def test_robots_cannot_share_a_shelter(self):
        self.assertEqual(fewest_moves(SHARED_FAVORITE), 2 + 4)

    def test_robots_in_the_way(self):
        self.assertEqual(fewest_moves(IN_THE_WAY), 5)

    def test_part1(self):
        self.assertEqual(part1(SHARED_FAVORITE + "\n" + IN_THE_WAY), 30)

    def test_broadcast(self):
        self.assertEqual(fewest_broadcasts(WALL_HOLDS_ONE), 3)

    def test_broadcast_matches_trying_everything(self):
        self.assertEqual(fewest_broadcasts(THREE_MAZES), try_everything(THREE_MAZES))

    def test_broadcast_with_no_solution(self):
        with self.assertRaises(ValueError):
            fewest_broadcasts(NEVER_TOGETHER)

    def test_part2(self):
        self.assertEqual(part2(WALL_HOLDS_ONE + "\n" + WALL_HOLDS_ONE), 9)
