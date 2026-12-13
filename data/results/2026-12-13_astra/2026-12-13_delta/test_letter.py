"""Brute-force latent letters, censored pieces, rejected copies and restarts."""

import math
import os
import subprocess
import tempfile
import unittest
from pathlib import Path

import numpy as np
from box.plaintext.latin17 import LETTERS17


def tiny():
    arcs = []
    for s in [0, 1]:
        for d in range(17):
            label = chr(97 + (d + s) % 17)
            arcs.append((s, 1 - s, d, label))
            if s == 0:
                arcs.append((s, 0, d + 17, label + "b"))
    return arcs


def enumerate_paths(text, arcs, reset, eps, source):
    def follow(s, p, rem, history, prob):
        if not rem:
            yield prob, history
            return
        noise = eps * (1 + "aba".count(rem[0])) / 30
        for t in (0, 1):
            yield from follow(t, 17, rem[1:], history + [-1], prob * noise / 2)
        for a, b, d, w in arcs:
            if a != s or not (rem.startswith(w) or w.startswith(rem)):
                continue
            move = (1 - eps) * source[p, d % 17] / (1 if s else 2)
            for t in ([0, 1] if reset else [b]):
                yield from follow(t, d % 17, rem[len(w) :], history + [d], prob * move / (2 if reset else 1))

    for s in [0, 1]:
        yield from follow(s, 17, text, [], 0.5)


class Letters(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.work = tempfile.TemporaryDirectory()
        cls.folder = Path(cls.work.name)
        cls.bin = Path(os.environ.get("LETTER_BIN", cls.folder))
        for name in ["letter", "letter_read"]:
            if not (cls.bin / name).exists():
                assert cls.bin == cls.folder
                subprocess.run(
                    [
                        "g++",
                        "-std=c++17",
                        "-O1",
                        str(Path(__file__).with_name(name + ".cpp")),
                        "-o",
                        str(cls.folder / name),
                    ],
                    check=True,
                    timeout=40,
                )
        cls.arcs = tiny()
        cls.graph = (
            f"2 {len(cls.arcs)}\n" + "".join(f"{a} {b} {d} {w}\n" for a, b, d, w in cls.arcs) + "1 0 aba\n2 1 baab\n"
        )
        cls.language = np.full((18, 17), 0.4 / 16)
        for i in range(18):
            cls.language[i, (i + 1) % 17] = 0.6
        np.savetxt(cls.folder / "source", cls.language)

    @classmethod
    def tearDownClass(cls):
        cls.work.cleanup()

    def test_posterior(self):
        for reset in [0, 1]:
            output = subprocess.check_output(
                [self.bin / "letter", self.folder / "source", "1", "1", "0", str(reset)],
                input=self.graph,
                text=True,
                timeout=5,
            ).splitlines()
            eps = 0.1
            matrix = np.full((18, 17), 1 / 17)
            for line in output:
                a = line.split()
                self.assertAlmostEqual(eps, float(a[6]))
                train = list(enumerate_paths("aba", self.arcs, reset, eps, matrix))
                test = list(enumerate_paths("baab", self.arcs, reset, eps, matrix))
                den = sum(v for v, h in train)
                self.assertAlmostEqual(-math.log2(den) / 3, float(a[3]))
                self.assertAlmostEqual(-math.log2(sum(v for v, h in test)) / 4, float(a[5]))
                cnt = np.ones((18, 17))
                errors = 0.0
                for prob, h in train:
                    p = 17
                    for d in h:
                        if d < 0:
                            errors += prob / den
                            p = 17
                        else:
                            cnt[p, d % 17] += prob / den
                            p = d % 17
                eps = (1 + errors) / (2 + errors + cnt.sum() - 306)
                matrix = cnt / cnt.sum(axis=1, keepdims=True)
            self.assertEqual(len(output), 2)

    def test_copy_learning(self):
        for mode in [1, 2]:
            lines = subprocess.check_output(
                [self.bin / "letter", self.folder / "source", "1", "2", "1", "0", str(mode)],
                input=self.graph,
                text=True,
                timeout=5,
            ).splitlines()
            params = {x.split()[0]: [float(w) for w in x.split()[1:]] for x in lines if not x.startswith("round")}
            weights = np.array(params["copies"]).reshape((4, 17))
            self.assertTrue(np.allclose(weights.sum(axis=0), 1.0))
            if mode == 2:
                probs = params["local"]
                self.assertEqual(len(probs), len(self.arcs))
                for s in [0, 1]:
                    for i in range(17):
                        total = sum(w for w, (a, _, d, _) in zip(probs, self.arcs) if a == s and d % 17 == i)
                        self.assertAlmostEqual(total, 1.0)

    def test_decode(self):
        fit = self.folder / "fit"
        fit.write_text(f"round 9 3 2 4 2 .1 {LETTERS17}\n")
        line = subprocess.check_output(
            [self.bin / "letter_read", self.folder / "source", "1", fit], input=self.graph, text=True, timeout=5
        )
        score = max(v for v, h in enumerate_paths("baab", self.arcs, False, 0.1, self.language))
        self.assertAlmostEqual(math.log2(score), float(line.split()[4]), places=4)


if __name__ == "__main__":
    unittest.main()
