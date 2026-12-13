"""Cross-check the mechanical projections on short examples."""

import unittest
from pathlib import Path

from seam_crib import Discs, Split, close, cut, fragments, layout
from seam_daiin import daiin
from seam_link import Chain, rot
from seam_replay import replay
from seam_walk import walks


class TestSeam(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.words = {loc: row for loc, row in fragments() if loc in {f"f83r.{i}" for i in [1, 2, 3, 4, 6]}}
        cls.rings = layout(Discs.drawn(), cut.UNIT, False)
        cls.r = Split(cls.rings, (52, 52))

    def test_positions(self):
        for d in range(-68, 69):
            for j in range(17):
                self.assertEqual(rot(1 << j, d), 1 << ((d + j) % 17))
        sizes, shapes, _ = walks(self.r, "qekaiin")
        self.assertEqual(sum(sizes.values()), 47)
        self.assertTrue(all(len(p) == 1 and p[0][1] == 17 for p in sizes))
        self.assertEqual(shapes, {(0, 0, 7), (0, 11, 11, 1), (0, 11, 11, 9)})

    def test_join(self):
        row = self.words["f83r.4"]
        free, match = close(self.r, row)
        self.assertEqual(free, {(0, 0, 7), (0, 11, 11, 1)})
        self.assertEqual(len(match), 22)
        chain = Chain(self.r, [row])
        for z, q, k in match:
            self.assertIsNotNone(chain.solve(chain.rows, {"chedy": {z: 1}, "qekaiin": {q: 1 << k}}))

    def test_daiin(self):
        a = daiin(self.r, self.words["f83r.3"])
        b = daiin(self.r, self.words["f83r.4"])
        right = next(iter(b.values()))
        self.assertEqual(len(right), 13)
        left = next(vals for (s, path, t), vals in a.items() if s == (8, 52) and t == (60, 44))
        self.assertEqual(len(left), 6)
        self.assertFalse(left & right)

    def test_recorded_witness(self):
        groups = {}
        data = iter(Path(__file__).with_name("seam_replay_run.txt").read_text().splitlines())
        for loc, words in sorted(self.words.items()):
            head = next(data).split()
            self.assertEqual(head[0], loc)
            a, b, l = map(int, head[-3:])
            self.assertIn(((b - a) % 68, (l - a) % 68), self.r.start)
            trace = []
            for word in words:
                w, seq, *path = next(data).split()
                self.assertEqual(w, word)
                vals = [step.split("/") for step in path]
                path = [(int(p), piece, int(k)) for p, k, piece in vals]
                inp = tuple(p % 17 for p, _, _ in path)
                self.assertEqual(inp, tuple(map(int, seq.split(","))))
                self.assertEqual(groups.setdefault(w, inp), inp)
                trace.append(path)
            replay(self.rings, ((b - a) % 68, (l - a) % 68), a, trace, words)
        self.assertEqual(groups["qokaiin"], groups["qekaiin"])
        self.assertEqual(next(data), "verified 5 46 36")


if __name__ == "__main__":
    unittest.main()
