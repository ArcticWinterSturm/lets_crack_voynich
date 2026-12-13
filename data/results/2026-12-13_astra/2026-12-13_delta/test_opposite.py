"""Half-turn invariants, a second minimum-cover algorithm and a small likelihood check."""

import itertools
import math
import os
import subprocess
import tempfile
import unittest
from fractions import Fraction
from pathlib import Path

from box.plaintext.latin17 import LETTERS17
from opposite import capacity, minimum
from opposite_data import Mirror, states
from opposite_edits import bound, visible
from opposite_heads import form, slots


class Opposite(unittest.TestCase):
    def test_graph(self):
        rings = Mirror(False).rings
        for shift, head in [(15, "sh"), (32, "sal"), (52, "d")]:
            graph = states(rings, shift)
            blocked = []
            for s in range(136):
                all_turns = [(t, w) for t, d, w in graph[s, 0] if d == 34]
                self.assertTrue(all(w.startswith(head) for t, w in all_turns))
                repeat = [w for t, w in all_turns if t % 2 == s % 2]
                self.assertEqual(repeat, [form(rings, shift, 3 + s % 2)])
                if len(all_turns) == 1:
                    blocked.append(s)
            self.assertEqual(blocked, [18, 20, 22, 47, 48])

    def test_cover(self):
        vocab = {w[i:j] for w in ["sal", "ab", "bbb"] for i in range(len(w)) for j in range(i + 1, len(w) + 1)}
        for xs in itertools.product("abs", repeat=5):
            x = "".join(xs)
            choices = []
            for mask in range(16):
                cuts = [0] + [j + 1 for j in range(4) if (mask >> j) & 1] + [5]
                if all(j - i == 1 or x[i:j] in vocab for i, j in itertools.pairwise(cuts)):
                    choices.append(len(cuts) - 1)
            self.assertEqual(minimum(x, vocab), min(choices))
        self.assertEqual(capacity("salsalsa", "sal"), (1, 1))
        self.assertEqual(slots("ssalksalsal", {"salk", "sals"}), (2, 1))

    def test_edits(self):
        vocab = {w[i:j] for w in ["sal", "ab", "bbb"] for i in range(len(w)) for j in range(i + 1, len(w) + 1)}
        targets = ("sal",)
        for letters in itertools.product("sal", repeat=5):
            text = "".join(letters)
            n = minimum(text, vocab)
            for i in range(6):
                for remove in [0, 1]:
                    for extra in ["", "s", "a", "l"]:
                        other = text[:i] + extra + text[i + remove :]
                        self.assertLessEqual(abs(n - minimum(other, vocab)), 2)
                        for clipped in (False, True):
                            self.assertLessEqual(visible(text, targets, clipped) - visible(other, targets, clipped), 1)
        self.assertEqual(bound(51545, 327, Fraction(94377, 3654799)), 955)

    def test_four_rules(self):
        # A is one of three choices for input delta zero, and requires the same ring.
        rows = []
        for i in [0, 1]:
            rows.extend([f"{i} {i} 34 a", f"{i} {1-i} 34 b", f"{i} {i} 0 c"])
            rows.extend(f"{i} {i} {d} d" for d in range(1, 17))
        graph = f"2 {len(rows)}\n" + "\n".join(rows) + "\n1 0 aaa\n2 1 aa\n"
        with tempfile.TemporaryDirectory() as work:
            folder = Path(work)
            model = folder / "uniform"
            model.write_text((" ".join([str(1 / 17)] * 17) + "\n") * 18)
            binary = os.environ.get("OPPOSITE_BIN")
            if not binary:
                binary = str(folder / "opposite")
                subprocess.run(
                    ["g++", "-std=c++17", "-O1", str(Path(__file__).with_name("opposite.cpp")), "-o", binary],
                    check=True,
                    timeout=40,
                )
            line = subprocess.check_output([binary, model, "1", LETTERS17, ".1"], input=graph, text=True, timeout=10)
            error = 0.1 * 4 / 30
            target = 0.9 / 17
            for value, weight in zip(line.split()[2:], [1 / 3, 1 / 2, 0, 1]):
                p = error * (error + target / 3) + target / 3 * (error + target * weight)
                self.assertAlmostEqual(float(value), math.log2(p))


if __name__ == "__main__":
    unittest.main()
