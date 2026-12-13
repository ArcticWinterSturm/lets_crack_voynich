"""Check the first-marker variants, the half-turn proposal and matching cells."""

import itertools
import unittest
from collections import Counter, defaultdict

from initial_units import read
from next_a import firm_pairs, hits
from setting import ZERO, branches, opposed
from shared import KEYS, machine


class Setting(unittest.TestCase):
    def test_components(self):
        for k in KEYS:
            r = machine(k)
            for d in (16, 46):
                self.assertEqual(r.rings[1][(d - 52) % 68][0], "d")
                self.assertEqual(r.replay((d,))[1], "daiin")
            self.assertEqual(r.replay((21, 34))[1], "pdaiin")
            self.assertEqual(
                {z for s, z in branches(r, "d", "daiin")},
                {z for s, z in r.walk(ZERO, "ddaiin") if r.step((0, 0, 0), z[0])[1] == "d"},
            )
            if k != 3272:
                self.assertEqual(r.replay((42, 13))[1], "ddaiin")

    def test_half_turn(self):
        # q begins a movement. Independently enumerate aligned routes.
        for k in KEYS:
            r = machine(k)
            self.assertFalse(any("q" in w[1:] for opts in r.edges.values() for _, w, t in opts))
            for x in ("qokeeyrchedy", "qokeeyrcheey"):
                routes = [z for s in r.history for _, z in r.walk(s, x)]
                self.assertTrue(routes)
                valid = [z for z in routes if all((d - e) % 17 or abs(d - e) == 34 for d, e in itertools.pairwise(z))]
                self.assertEqual(bool(valid), k == 35272)
                self.assertGreaterEqual(opposed(r, x), len(valid))
                self.assertEqual(bool(opposed(r, x)), k == 35272)

    def test_counts(self):
        rows = read()
        cells = defaultdict(list)
        for p, l, left, short, b, a in firm_pairs(rows, True):
            cells[p, a].append((short, b[0] == "a"))
        c = Counter(x for cell in cells.values() if {s for s, q in cell} == {True, False} for x in cell)
        self.assertEqual([c[s, q] for s in (True, False) for q in (True, False)], [43, 510, 20, 666])
        obs = [(s, b[:2], a) for p, l, left, s, b, a in hits(rows) if p == "f8v" and l == "6" and a == "d"]
        self.assertEqual(obs, [(False, "ct", "d"), (True, "ar", "d")])


if __name__ == "__main__":
    unittest.main()
