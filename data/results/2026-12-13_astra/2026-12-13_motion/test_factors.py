import unittest
from random import Random

from choice import Choice
from cuts import Discs, Factors, Last, Reader, cut, layout, loose, measured
from test_motion import replay


class FactorTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.d = Discs.drawn()
        cls.base = measured(cls.d)
        cls.readers = [Reader(Last(cls.base), k) for k in (3, 4)]
        cls.f = Factors(cls.readers)

    def test_minimal(self):
        for x in ("", "ii", "iiitee", "daiin", "qokeedy", "tol", "qotol", "damcth", "qokeedyqotaiin"):
            expected = [
                x[i:j]
                for i in range(len(x))
                for j in range(i + 1, len(x) + 1)
                if not self.f.accepts(x[i:j]) and self.f.accepts(x[i + 1 : j]) and self.f.accepts(x[i : j - 1])
            ]
            self.assertEqual(list(self.f.minimal(x)), expected)
            self.assertEqual(self.f.accepts(x, True), any(r.ends(x) for r in self.readers))

    def test_generated(self):
        rng = Random(17068)
        for r in self.readers:
            for _ in range(50):
                g, l = rng.choice(list(r.start))
                # Draw legal steps only, including across long chains.
                x = ""
                state = (g, l)
                for _ in range(12):
                    w, state = rng.choice([e for (s, c), edges in r.edges.items() if s == state for e in edges])
                    x += w
                self.assertTrue(self.f.accepts(x, True))
                self.assertTrue(self.f.accepts(x[1:-1]))
                self.assertFalse(list(self.f.minimal(x)))

    def test_failures(self):
        self.assertEqual(layout(self.d, cut.SIGN, False), self.base)
        free = Factors([loose(self.readers)])
        self.assertFalse(free.accepts("ii"))
        self.assertTrue(free.accepts("okee"))
        self.assertFalse(self.f.accepts("okee"))
        for r in self.readers:
            self.assertEqual({s for s, c in r.edges if c == "e" and r.edges[s, c]}, {(66, 0), (53, 0)})
        for runs in (False, True):
            table = layout(self.d, cut.SIGN, runs)
            m = Choice(table)
            tied = Reader(m, "either-tie")
            self.assertFalse(Factors([tied]).accepts("okee"))
            self.assertEqual(bool(tied.ends("daiin")), runs)
            self.assertEqual(replay(table, (0, 11, 11), (53, 42))[0], ["t", "ol"])
            self.assertEqual(replay(table, (0, 22, 0), (53, 42))[0], ["qot", "ol"])
            self.assertIn((52, 52), self.readers[1].start)
            a, b, l = 0, 52, 52
            for p, k, w in [(37, 4, "qo"), (52, 3, "ke"), (48, 4, "e"), (12, 4, "d"), (8, 3, "y")]:
                self.assertIn(((p - a) % 68, w, k), list(m.moves((b - a) % 68, (l - a) % 68, "", "either")))
                a, b = (p, b) if k == 3 else (a, p)
                l = p


if __name__ == "__main__":
    unittest.main()
