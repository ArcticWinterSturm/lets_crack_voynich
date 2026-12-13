"""Small checks on the shift profiles and on the conditional random-pair variance."""

import unittest
from itertools import permutations

import numpy as np
from marker_assign import matches
from marker_cross import selected
from marker_report import forecast, groups, pair_score, unit


class Markers(unittest.TestCase):
    def test_strata(self):
        rows = [("f1r.1", "0", "0", "p"), ("f1r.2", "0", "1", "p"), ("f1r.3", "0", "0", "y"), ("f1r.4", "0", "0", "y")]
        self.assertEqual(groups(rows), [[0, 2, 3]])
        choices = list(selected(rows, [{"a"}, set(), {"x"}, {"c"}], [{"x"}, set(), {"d"}, {"k"}]))
        self.assertEqual(choices[0][1], [(0, 3), (2, 3)])

    def test_variance(self):
        x = unit(np.array([[1.0, 2.0, 3.0], [2.0, 4.0, 1.0], [2.0, 1.0, 0.0]]))
        y = unit(np.array([[0.0, 2.0, 1.0], [3.0, 1.0, 1.0], [0.0, 1.0, 3.0]]))
        raw = np.array([(x * y[list(z)]).sum() for z in permutations(range(3))])
        n, avg, z, _, _ = pair_score(x, y, [[0, 1, 2]])
        self.assertEqual(n, 3)
        self.assertAlmostEqual(avg, (raw[0] - raw.mean()) / 3, places=5)
        self.assertAlmostEqual(z, (raw[0] - raw.mean()) / raw.std(), places=2)

    def test_transfer(self):
        labels = [
            ("f1r.1", "0", "1", "p"),
            ("f1r.2", "0", "1", "q"),
            ("f2r.1", "1", "1", "p"),
            ("f2r.2", "1", "1", "q"),
        ]
        x = np.array([[1.0, 0.0], [0.0, 1.0], [1.0, 0.0], [0.0, 1.0]])
        blocks = groups(labels)
        self.assertEqual(matches(x, labels, blocks), [(1, 1, 0, 0, 1.0)] * 2)
        pred = forecast(x, labels, blocks)
        x[[0, 1]] = x[[1, 0]]
        self.assertTrue(np.allclose(forecast(x, labels, blocks)[:2], pred[:2]))
        self.assertEqual(matches(x, labels, blocks), [(1, 0, 1, 0, 0.0)] * 2)


if __name__ == "__main__":
    unittest.main()
