"""Partial-key completions and matched shuffles on additional neighbouring pairs."""

import json
import random
import sys
from itertools import permutations
from pathlib import Path

from latin_probe import spell, vocab


def main(path):
    data = json.loads((path / "sixteen.json").read_text())
    common = sorted(set.intersection(*({(int(i), v) for i, v in m.items()} for f, m in data)))
    residues = [i for i, v in common]
    letters = [v for i, v in common]
    free = sorted(set(range(17)) - set(residues))
    remain = sorted(set(range(17)) - set(letters))
    rows = json.loads((path / "alternatives.json").read_text())
    print("rows", len(rows), "unreadable", sum(not r for r in rows), "partial key size", len(common))
    rng = random.Random(822031)
    ref = vocab()
    controls = [letters] + [rng.sample(letters, len(letters)) for _ in range(99)]
    for minimum in [5, 20, 100]:
        lex = {w for w, n in ref.items() if n >= minimum}

        def score(key, lex=lex):
            return sum(any(tuple(key[i] for i in k) in lex for k in row) for row in rows)

        maxima = []
        for n, sample in enumerate(controls):
            counts = []
            for perm in permutations(remain):
                d = dict(zip(residues, sample)) | dict(zip(free, perm))
                key = tuple(d[i] for i in range(17))
                hits = score(key)
                counts.append(hits)
                if n == 0:
                    print(minimum, spell(key), hits)
            maxima.append(max(counts))
        v = maxima[0]
        ctrl = maxima[1:]
        print(
            "minimum",
            minimum,
            "best",
            v,
            "controls",
            len(ctrl),
            "min median max",
            min(ctrl),
            sorted(ctrl)[49],
            max(ctrl),
            "at least",
            sum(c >= v for c in ctrl),
            flush=True,
        )


if __name__ == "__main__":
    main(Path(sys.argv[1]))
