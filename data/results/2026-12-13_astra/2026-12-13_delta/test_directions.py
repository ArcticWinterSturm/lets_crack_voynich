"""Cross-check first blank searches with direct absolute wheel moves."""

import unittest

import numpy as np
from bench_controls import LABELS, encode, units
from directions import ACTIONS, KEYS, first_gap, machine, prepare


class Directions(unittest.TestCase):
    def test_packed_text(self):
        texts, matrix, starts, _fold, offsets, powers = prepare(1)
        ix = offsets + np.add.reduceat(matrix[0] * powers, starts)
        self.assertEqual([texts[i] for i in ix], [encode(row) for row in units() if any(u in LABELS for u in row)])

    def test_step(self):
        for key in KEYS:
            r = machine(key)
            for s in r.history:
                for k, sign in ACTIONS:
                    for origin in ["pointer", "last"]:
                        start = (s[1] - 52) if origin == "last" else (0 if k == 3 else s[0])
                        candidates = []
                        for d in range(68):
                            if r.select(d) != k:
                                continue
                            (a, b, l), piece = r.step((0, *s), d)
                            distance = sign * ((a if k == 3 else b) - start) % 68
                            if not piece and distance:
                                candidates.append((distance, d, ((b - a) % 68, (l - a) % 68)))
                        self.assertEqual(
                            first_gap(r, s, k, sign, origin, False), min(candidates)[1:] if candidates else None
                        )


if __name__ == "__main__":
    unittest.main()
