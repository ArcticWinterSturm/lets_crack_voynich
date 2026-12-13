"""Replay in absolute coordinates to check the relative-coordinate search."""

import unittest

from context import Reader
from reach import Discs, Last, measured, reachable


def replay(layout, state, places, tie=3):
    a, b, last = state
    words = []
    for p in places:
        da = min((p - a) % 68, (a - p) % 68)
        db = min((p - b) % 68, (b - p) % 68)
        k = tie if da == db else 3 if da > db else 4
        first = layout[1][(p - last) % 68][0]
        second = layout[k][(p - (a if k == 3 else b)) % 68][int(bool(first))]
        assert (first + second) and "@" not in first + second
        words.append(first + second)
        if k == 3:
            a = p
        else:
            b = p
        last = p
    return words, (a, b, last)


class LastTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.layout = measured(Discs.drawn())
        cls.machine = Last(cls.layout)

    def test_histories(self):
        for tie in (3, 4):
            states = reachable(self.machine, tie)
            self.assertEqual(len(states), 134)
            self.assertTrue(all(last in (0, b) for b, last in states))
            self.assertNotIn((0, 48), states)
            self.assertNotIn((0, 46), states)
            for gap, outer in ((11, 11), (22, 0)):
                self.assertIn((gap, outer), states)
        self.assertEqual(replay(self.layout, (67, 67, 67), [0, 11])[1], (0, 11, 11))
        self.assertEqual(replay(self.layout, (22, 22, 22), [0])[1], (0, 22, 0))

    def test_pair(self):
        for state, prefix in [((0, 11, 11), "t"), ((0, 22, 0), "qot")]:
            self.assertEqual(replay(self.layout, state, [53]), ([prefix], (0, 53, 53)))
            self.assertEqual(replay(self.layout, state, [53, 42]), ([prefix, "ol"], (42, 53, 42)))

    def test_context(self):
        r = Reader(self.machine, 3)
        self.assertIn((11, 11), r.run("tchdyqol", [(0, 0)]))
        self.assertNotIn((22, 0), r.run("darchdotedy", [(0, 0)]))
        self.assertIn((22, 0), r.run("darchdotedy", [(63, 0)]))
        for x in ("tal", "okedy"):
            self.assertTrue(r.run(x, [(11, 0)]))


if __name__ == "__main__":
    unittest.main()
