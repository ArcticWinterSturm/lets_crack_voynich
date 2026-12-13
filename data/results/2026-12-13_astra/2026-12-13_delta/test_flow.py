"""Small independent path sums, fitted escape probability and permutation invariants."""

import math
import os
import subprocess
import tempfile
import unittest
from pathlib import Path

from flow_data import compact, group, machine, wiring


class Flow(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.work = tempfile.TemporaryDirectory()
        cls.binary = os.environ.get("FLOW_BINARY")
        if not cls.binary:
            cls.binary = str(Path(cls.work.name) / "flow")
            subprocess.run(
                ["g++", "-std=c++17", "-O1", str(Path(__file__).with_name("flow.cpp")), "-o", cls.binary],
                check=True,
                timeout=40,
            )

    @classmethod
    def tearDownClass(cls):
        cls.work.cleanup()

    def test_graph(self):
        self.assertEqual(compact("kainytaiinaiiinann"), "kNytNNann")
        states = sorted(machine(3528).history)
        perm = wiring(states, 1)
        self.assertEqual(sorted(perm.values()), states)
        self.assertGreater(sum(x != y for x, y in perm.items()), 100)
        self.assertTrue(all(group(x) == group(y) for x, y in perm.items()))

    def test_tiny(self):
        # The training string consists of a single character. The longer
        # emission ab must be counted although its last character is missing.
        graph = """2 4
0 0 0 ab
0 1 1 b
1 1 0 a
1 0 1 a
1 0 a
2 1 aba
"""
        for reset in [0, 1]:
            for it in [0, 1]:
                lines = subprocess.check_output(
                    [self.binary, "1", str(it), str(reset), "2"], input=graph, text=True, timeout=5
                ).splitlines()
                error = 0.1 * 2 / 28
                den = error + 0.9 * 3 / 4
                theta = (0.5, 0.5)
                eps = 0.1
                if it:
                    theta = ((1 + 0.45 / den) / (2 + 0.675 / den), (1 + 0.225 / den) / (2 + 0.675 / den))
                    eps = (1 + error / den) / 3
                for expected, seen in zip(theta, map(float, lines[-1].split()[1:])):
                    self.assertAlmostEqual(expected, seen)
                self.assertAlmostEqual(float(lines[-3].split()[-1]), eps)

                def fresh(x):
                    return (score(0, x) + score(1, x)) / 2

                def score(s, x, eps=eps, theta=theta, reset=reset):
                    if not x:
                        return 1.0
                    p = eps * (1 + int(x[0] == "a")) / 28 * fresh(x[1:])
                    for d, w in enumerate([["ab", "b"], ["a", "a"]][s]):
                        if not (w.startswith(x) or x.startswith(w)):
                            continue
                        rest = x[len(w) :]
                        p += (1 - eps) * theta[d] * (fresh(rest) if reset else score(s ^ d, rest))
                    return p

                self.assertAlmostEqual(math.log2(fresh("aba")), float(lines[-2].split()[-1]))


if __name__ == "__main__":
    unittest.main()
