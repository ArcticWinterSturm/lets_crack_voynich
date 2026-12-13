"""Cross-check neighbour sets, the two excluded pages and the proposed blank."""

import unittest
from pathlib import Path

from exclude import prefix
from mirror import fragments
from replay104 import search, verify
from shared import KEYS, data, machine, options, sets
from silent import probe
from stable import stable


class SharedTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.hits = data()
        cls.rows = dict(fragments())
        cls.models = [machine(key) for key in KEYS]

    def test_population(self):
        self.assertEqual(len(self.hits), 2231)
        self.assertEqual(sum(map(len, self.hits.values())), 30150)
        fixed = stable(Path(__file__).with_name("shared_rows.txt"))
        self.assertEqual((len(fixed), sum(n >= 10 for n, _, _ in fixed)), (35, 19))

    def test_masks(self):
        for r in self.models:
            ids = {s: 1 << i for i, s in enumerate(r.history)}
            ends, _ = sets(r)
            for w in ("", "qotey", "qokar", "chedy", "qokain", "aiin", "qokal", "yteey", "sh", "otedy", "qokeeey"):
                pairs = {(s, t) for s in r.history for t, z in r.walk(s, w)}
                self.assertEqual(
                    ends(w), (sum(ids[s] for s in {x for x, y in pairs}), sum(ids[t] for t in {y for x, y in pairs}))
                )

    def test_two_pages_out(self):
        for r in self.models:
            ends, paths = sets(r)
            dom = {}
            for w, n in [("qotey", 19), ("qokar", 119)]:
                p = paths(w)
                valid = [
                    k
                    for l, a, b in self.hits[w]
                    if l.split(".")[0] not in ("f104r", "f86v3") and (k := options(p, ends(a)[1], ends(b)[0])[0])
                ]
                self.assertEqual(len(valid), n)
                dom[w] = set.intersection(*valid)
            self.assertEqual(dom["qotey"], {(3, 14, 11, 13)})
            self.assertIn((4, 6, 1), dom["qokar"])
            first = {t for s in r.history for t, _ in r.walk(s, "qotey", (3, 14, 11, 13))}
            for k in dom["qokar"]:
                second = {t for s in first for t, _ in r.walk(s, "qokar", k)}
                self.assertTrue(prefix(r, second, "ch"))
                self.assertFalse(prefix(r, second, "che"))

    def test_blank(self):
        line = self.rows["f104r.17"]
        for r in self.models:
            ok, ways = probe(r)(line[2:5], {"qotey": (3, 14, 11, 13), "qokar": (4, 6, 1)})
            self.assertFalse(ok)
            self.assertIn(24, ways[0])
            self.assertEqual(r.rings[1][40], ("", ""))
            self.assertEqual(r.rings[3][65], ("", ""))
            state = (0, 52, 52)
            pieces = []
            for d in (37, 31, 11, 30, 24, 38, 23, 1, 35, 26, 13, 17):
                state, piece = r.step(state, d)
                pieces.append(piece)
            self.assertEqual(pieces, ["qo", "t", "e", "y", "", "qok", "a", "r", "ch", "e", "d", "y"])
            witness = search(r, line, set(range(68)))
            self.assertTrue(witness)
            verify(r, line, *witness)


if __name__ == "__main__":
    unittest.main()
