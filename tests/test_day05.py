import unittest

from days.day05 import press, reachable


class Day05Test(unittest.TestCase):
    def test_press(self):
        cases = [
            ("4", 0, 4),
            ("4", 52, 524),
            ("*6", 15, 90),
            ("/4", 39, 9),
            ("2->70", 1232, 170370),
            ("0->5", 0, 5),
            ("oct", 64, 100),
            ("bksp", 64, 6),
            ("bksp", 6, 0),
        ]
        for button, before, after in cases:
            with self.subTest(button=button, before=before):
                self.assertEqual(press(button, before), after)

    def test_reachable(self):
        self.assertEqual(reachable(["2", "*3"], 2), {0, 2, 22, 6})

    def test_reachable_with_a_screen_limit(self):
        self.assertEqual(reachable(["2", "*3"], limit=20), {0, 2, 6, 18})
