import unittest

from days.day08 import letter_at


def build(seed: str, steps: int) -> str:
    """The slow way: really build the string, following the steps literally."""
    text = seed
    for n in range(1, steps + 1):
        text += text[n - 1 : 2 * n - 1][::-1]
    return text


class Day08Test(unittest.TestCase):
    def test_matches_the_string_built_step_by_step(self):
        expected = build("qwerty", 60)
        actual = "".join(letter_at("qwerty", i + 1) for i in range(len(expected)))
        self.assertEqual(actual, expected)
