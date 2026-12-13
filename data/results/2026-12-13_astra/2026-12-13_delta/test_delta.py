"""Run from data with the motion, phase and scripts directories on PYTHONPATH."""

import unittest

from ceiling import Loose
from differences import Difference
from forbidden import factors
from generalize import compact, cost, spec
from minims import Vary
from mirror import Mirror, disc, fragments
from next_latin import constrained
from offsets import STRINGS, Split, repeat
from order_check import Fixed
from witness import witnesses


class Check(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.r = Mirror()

    def test_offset_reduction(self):
        for runs in [True, False]:
            rings = Mirror(runs).rings
            survivors = [[], [], [], []]
            for shift in range(68):
                m = Split(rings, (shift, shift))
                f = factors(m)
                valid = all(f(x) for x in STRINGS[:3])
                if shift == 52:
                    self.assertFalse(f("oeryche"))
                f.cache_clear()
                if not valid:
                    continue
                survivors[0].append(shift)
                if m.run("ytaiin" * 3, m.start):
                    survivors[1].append(shift)
                for n in (2, 3):
                    if repeat(m, "ytaiin", n, shift):
                        survivors[n].append(shift)
            self.assertEqual(survivors, [[2, 28, 36, 39, 48, 52, 59], [2, 28, 48, 52, 59], [52, 59], [52]])

    def test_graph(self):
        r = self.r
        self.assertEqual(cost(8176, 6), 10)
        self.assertEqual(spec(8176, 6), "".join(str(disc(d)) for d in range(68)))
        m = Difference(r.rings, 52, flip=6)
        start = compact(m, [8176])
        self.assertEqual(set(r.history), {s for s, v in start.items() if v})
        a = {(s, w, t, d) for (s, c), opts in m.edges.items() if s in r.history for w, t, d, k in opts if m.masks[d, k]}
        b = {(s, w, t, d % 17) for (s, c), opts in r.edges.items() for d, w, t in opts}
        self.assertEqual(a, b)

    def test_witness(self):
        self.assertEqual(sum(ws.count("qokeedy") for l, ws, path in witnesses(self.r)), 9)

    def test_repeat(self):
        s = dict(fragments())["f86v3.3"][:4]
        self.assertEqual({q[1] for q in constrained(self.r, s)}, {(13, 14, 7)})

    def test_factors(self):
        m = Loose(self.r.rings)
        f = factors(m)
        self.assertTrue(f("aiin"))
        self.assertFalse(f("ain"))
        self.assertTrue(factors(Vary(m))("ain"))
        self.assertFalse(factors(Fixed(self.r))("ckh"))


if __name__ == "__main__":
    unittest.main()
