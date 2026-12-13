"""Small independent checks on the two search implementations and the replay."""

import os
import unittest
from collections import Counter
from itertools import product

from collision import emit, example
from constraints import rotate
from cut_check import ends, prefix
from disc_map import MASK
from from_zero import starts
from latin_probe import Lexicon
from loops import pieces, routes
from overhang import screen
from phase_order import Discs, cut, layout
from split import Split
from two import solve
from words17 import signature


class TestPhase(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rings = layout(Discs.drawn(), cut.UNIT, True)

    def test_loops(self):
        expected = (16, 0, 8, 11, 11, 66, 58)
        for atom, runs in product((cut.SIGN, cut.UNIT), (False, True)):
            rings = layout(Discs.drawn(), atom, runs)
            got = [
                (k, s, d)
                for k in (3, 4)
                for s in range(68)
                for d in routes(pieces(rings, k, s), "qokeedy")
                if sum(d) % 17 == 0
            ]
            self.assertEqual({(k, s) for k, s, d in got}, {(4, 32)})
            self.assertIn((4, 32, expected), got)
        r = Split(self.rings, (32, 32))
        a = [16, 16, 24, 35, 46, 44, 34]
        b = [50, 50, 58, 1, 12, 10, 0]
        self.assertEqual([x % 17 for x in a], [x % 17 for x in b])
        state, text = emit(r, (0, 0, 32), [(p, 4) for p in a + b])
        self.assertEqual(state, (0, 0, 32))
        self.assertEqual("".join(text), "qokeedy" * 2)

    def test_forced_end(self):
        for runs in (False, True):
            r = Split(layout(Discs.drawn(), cut.UNIT, runs), (43, 52))
            self.assertFalse(any("q" in w[1:] for options in r.edges.values() for w, t in options))
            pattern = (0, 15, 8, 9, 6, 7)
            self.assertEqual(screen(r)[1:], ({pattern}, set()))
            self.assertEqual(ends(r, pattern), {(19, 43)})
            self.assertEqual(r.edges[(19, 43), "c"], [("ch", (56, 43))])
            self.assertFalse(prefix(r, [(56, 43)], "e"))

    def test_replay(self):
        (u, a, x), (v, b, y) = example()
        self.assertEqual((len(u), a, b), (45, (2, 24, 8), (2, 24, 8)))
        self.assertEqual([(i, p, q) for i, (p, q) in enumerate(zip(u, v)) if p != q], [(37, (50, 4), (67, 4))])
        self.assertNotEqual(x, y)

    def test_masks(self):
        keys = [0, 1, 17, 321, 25407, 131071]
        for k in keys:
            self.assertEqual(rotate(1 << k), 1 << (((k << 1) & 131071) | (k >> 16)))
            for i in range(17):
                self.assertEqual((MASK[i, 4] >> k) & 1, (k >> i) & 1)
        r = Split(self.rings, (43, 52))
        reached, _ = starts(r, keys)
        for j, k in enumerate(keys):
            # Single-key scalar traversal independent of the bitset frontier.
            todo = [((0, 0), 0)]
            seen = set(todo)
            while todo:
                (g, l), a = todo.pop()
                for p in range(68):
                    disc = 3 + ((k >> ((a + p) % 17)) & 1)
                    h = self.rings[1][(p - l) % 68][0]
                    w = h + self.rings[disc][(p - (0 if disc == 3 else g)) % 68][int(bool(h))]
                    if not w or "@" in w:
                        continue
                    nxt = (((g - p) % 68, 43), (a + p) % 17) if disc == 3 else ((p, (p + 52) % 68), a)
                    if nxt not in seen:
                        seen.add(nxt)
                        todo.append(nxt)
            self.assertEqual({s for s, m in reached.items() if m >> j & 1}, seen)

    def test_bijection(self):
        lex = Lexicon(Counter({(0, 0): 3, (0, 1): 4, (1, 0): 4, (1, 2): 5}), 3)
        self.assertEqual(signature((4, 4, 0, 2)), (0, 0, 1, 2))
        self.assertEqual(list(lex.search(((4, 4), (4, 5), (5, 6)), {})), [{4: 0, 5: 1, 6: 2}])

    @unittest.skipUnless(os.environ.get("TWO_BINARY"), "compile two.cpp first")
    def test_cpp(self):
        q = [("chol", 3), ("qokedy", 3), ("qokeedy", 3), ("qokchy", 2), ("or", 3), ("ytaiin", 3)]
        for a, b, *values in solve(os.environ["TWO_BINARY"], self.rings, q, 2):
            r = Split(self.rings, (int(a), int(b)))
            self.assertEqual(values, [int(bool(r.repeat(w, n, r.start))) for w, n in q])


if __name__ == "__main__":
    unittest.main()
