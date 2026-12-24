import unittest

from shared.grid import DOWN, Grid
from shared.search import BreadthFirstSearch


class GridTest(unittest.TestCase):
    def setUp(self):
        self.grid = Grid("ab\nca\n")

    def test_find(self):
        self.assertEqual(self.grid.find("a"), [(0, 0), (1, 1)])

    def test_neighbors_stay_on_the_grid(self):
        self.assertCountEqual(self.grid.neighbors((0, 0)), [(1, 0), (0, 1)])

    def test_step_can_leave_the_grid(self):
        self.assertEqual(Grid.step((1, 0), DOWN), (2, 0))


class BreadthFirstSearchTest(unittest.TestCase):
    def test_distances(self):
        graph = {"a": "bc", "b": "d", "c": "d", "d": "a", "unreachable": "a"}
        search = BreadthFirstSearch(graph.__getitem__)
        self.assertEqual(search.distances("a"), {"a": 0, "b": 1, "c": 1, "d": 2})
