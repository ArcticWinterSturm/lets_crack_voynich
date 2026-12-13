"""Cross-check unknown phase and posterior likelihood on a two-state graph."""

import math
import os
import subprocess
import tempfile
import unittest
from functools import lru_cache
from pathlib import Path

import numpy as np
from box.plaintext.latin17 import LETTERS17
from fixed_joint import differences
from fixed_report import overlap


def oracle(text, edges, lang):
    @lru_cache(None)
    def f(s, p, x):
        if not x:
            return 1.0
        val = 0.1 * (1 + "aba".count(x[0])) / 30 * sum(f(t, 17, x[1:]) for t in (0, 1)) / 2
        for a, b, d, w in edges:
            if a != s or not (x.startswith(w) or w.startswith(x)):
                continue
            for y in range(17):
                if p != 17 and y != (p + d) % 17:
                    continue
                q = lang[p, y] / (17 if p == 17 else 1)
                val += 0.9 * q * f(b, y, x[len(w) :]) / (1 if s else 2)
        return val

    return (f(0, 17, text) + f(1, 17, text)) / 2


class CheckFixed(unittest.TestCase):
    def test_rotation(self):
        for i in range(17):
            s = LETTERS17[i:] + LETTERS17[:i]
            self.assertEqual(overlap(LETTERS17, s), 17)
            self.assertEqual(list(differences("abba", s)), [1, 0, 16])

    def test_marginal(self):
        from test_letter import tiny

        arcs = tiny()
        graph = f"2 {len(arcs)}\n" + "".join(f"{a} {b} {d} {w}\n" for a, b, d, w in arcs) + "1 0 aba\n2 1 baab\n"
        lang = np.full((18, 17), 0.4 / 16)
        for i in range(18):
            lang[i, (2 * i + 1) % 17] = 0.6
        with tempfile.TemporaryDirectory() as work:
            folder = Path(work)
            np.savetxt(folder / "lang", lang)
            binary = os.environ.get("FIXED_BIN")
            if not binary:
                binary = str(folder / "fixed")
                subprocess.run(
                    ["g++", "-std=c++17", "-O1", str(Path(__file__).with_name("fixed_read.cpp")), "-o", binary],
                    check=True,
                    timeout=40,
                )
            outputs = []
            for key in [LETTERS17, LETTERS17[4:] + LETTERS17[:4], "-"]:
                line = subprocess.check_output(
                    [binary, folder / "lang", "1", key, ".1"], input=graph, text=True, timeout=10
                )
                p = oracle("baab", arcs, lang if key != "-" else np.ones((18, 17)) / 17)
                self.assertAlmostEqual(math.log2(p), float(line.split()[3]))
                outputs.append(line.split()[4])
            self.assertEqual(outputs[0], outputs[1])


if __name__ == "__main__":
    unittest.main()
