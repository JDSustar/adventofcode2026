import unittest

from days.day09 import Board, part1, part2, total_print_time


def repair(text: str) -> dict:
    board = Board(text)
    board.match_neighbors()
    return board.tiles()


class Day09Test(unittest.TestCase):
    def test_repair_follows_a_chain_of_deductions(self):
        tiles = repair("....\n.##.\n....\n")
        shown = "".join(tiles[r, c] for r in range(3) for c in range(4))
        self.assertEqual(shown, "F--7" "|##|" "L--J")

    def test_repair_leaves_out_what_it_cannot_deduce(self):
        # The middle can be two loops, stacked or side by side. The corners never change.
        tiles = repair("....\n....\n....\n....\n")
        self.assertEqual({tiles[p] for p in [(0, 0), (3, 3)]}, {"F", "J"})
        self.assertNotIn((1, 1), tiles)

    def test_part1(self):
        # F at factor 1, 7 at 1001, L at 2, J at 1002.
        self.assertEqual(part1("..\n..\n"), 5 * 1 + 7 * 1001 + 11 * 2 + 13 * 1002)

    def test_part2_avoids_two_small_loops(self):
        # Two separate 2x2 loops also fit the edges, but only one big loop is allowed.
        whole = {(0, c): s for c, s in enumerate("F--7")}
        whole |= {(1, c): s for c, s in enumerate("L--J")}
        self.assertEqual(part2("....\n....\n"), total_print_time(whole))
