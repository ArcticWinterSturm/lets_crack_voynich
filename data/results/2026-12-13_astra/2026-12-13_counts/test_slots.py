"""Cross-check the count-only move with the path search and the outer-ring bound."""

import unittest
from collections import defaultdict

from outer import candidates
from paired import match
from slots import Discs, Slots, counted, cut, measured, tie_choices


class CountTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.device = Discs.drawn()
        cls.rings = measured(cls.device)

    def test_outer(self):
        outer = self.rings[1]
        self.assertEqual(candidates("kol", outer), {(20, 54)})
        self.assertFalse(candidates("tol", outer))
        self.assertTrue(candidates("tol", counted(self.device, cut.UNIT, 1)[1]))

    def test_move(self):
        machine = Slots(self.rings)
        for k, pos, word in [(3, 37, "kol"), (3, 16, "qokol")]:
            path = next(
                t
                for t in machine.traces(word)
                if t.start == (pos, pos)
                and t.text == bytes([3, 16, 8])
                and t.steps[-1].after == (59, 16)
                and tie_choices(t) & (1 << (k - 3))
            )
            self.assertEqual("".join(s.output for s in path.steps), word)

    def test_paired_search(self):
        machine = Slots(self.rings)
        bases = ["kol", "oldy", "tol", "keey", "kalchdy", "oto", "kod", "kas"]
        expected = {}

        def index(x):
            traces = defaultdict(set)
            for path in machine.traces(x):
                traces[path.text, path.steps[-1].after].add((path.steps[0].place, tie_choices(path)))
            return traces

        for base in bases:
            left, right = index(base), index("qo" + base)
            pairs = {(i, j) for key in left.keys() & right.keys() for i, m in left[key] for j, n in right[key] if m & n}
            if pairs:
                self.assertTrue(pairs <= candidates(base, self.rings[1]))
                expected[base] = pairs
        self.assertEqual(match(machine, bases), expected)


if __name__ == "__main__":
    unittest.main()
