"""Cross-check one-edit recognition against exhaustive small strings."""

import unittest
from itertools import product
from types import SimpleNamespace

from mirror import Mirror, fragments
from next_latin import constrained
from one_edit import classify
from read_error import variants


class ErrorChecks(unittest.TestCase):
    def test_distance(self):
        machine = SimpleNamespace(start={0, 1}, edges={(0, "a"): [("ab", 1)], (1, "b"): [("b", 0)]})
        score = classify(machine)
        exact = {""}
        for words in range(1, 8):
            for start in range(2):
                exact.add("".join(("ab", "b")[(start + i) % 2] for i in range(words)))
        for n in range(1, 6):
            for seq in product("abx", repeat=n):
                x = "".join(seq)
                expected = 0 if x in exact else 1 if variants(x, list("abx")) & exact else 2
                self.assertEqual(score(x), expected, x)

    def test_isolated_repeat(self):
        words = dict(fragments())["f86v3.3"][1:4]
        self.assertEqual(constrained(Mirror(), words), {((13, 14, 7),)})


if __name__ == "__main__":
    unittest.main()
