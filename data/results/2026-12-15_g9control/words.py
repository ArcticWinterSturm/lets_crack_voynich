"""One panel and token pipeline for all 17 texts, including held-out pages."""

import csv
import json
from pathlib import Path
import random
import sys
from functools import lru_cache
import canon_alphabet as canon
from box.wheel import envelope
from box.sources import CANON

NAMES = ["real"] + [f"b{b}_{s}" for b in (0, 5) for s in range(52901, 52909)]
NNULL = 39
BENCH = ("cth", "ckh", "cph", "cfh")


def segments(root, name):
    pages = json.loads((root / (name + ".json")).read_text())
    for i, pg in enumerate(pages):
        for ln in pg["lines"]:
            w = ln["words"]
            start = 0
            for j in sorted(set(ln["break_after"]) | {len(w) - 1}):
                assert start <= j < len(w)
                yield i % 2, w[start : j + 1]
                start = j + 1


@lru_cache(maxsize=300000)
def measure(w):
    variants = envelope.decompose_spellings((w,), mode="wheel")
    return int(any(v.count() > 0 for v in variants)), w.count("oee"), tuple(w.count(b) for b in BENCH)


def save(path, rows):
    with path.open("w") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]), delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def run(root, number):
    name = NAMES[number]
    rng = random.Random(529000 + number)
    docs = list(segments(root, name))
    rows = []
    for odd in (0, 1):
        words = [w for k, line in docs if k == odd for w in line]
        assert len(words) == (11346, 11730)[odd]
        glyphs = [canon.GLYPHS.findall(w) for w in words]
        assert all(w == "".join(g) for w, g in zip(words, glyphs))
        for w in set(words):
            assert CANON.units(w)
        chars = sum(map(len, words))
        for rep in range(NNULL + 1):
            coverage = hits = benches = 0
            counts = dict.fromkeys(BENCH, 0)
            for w, g in zip(words, glyphs):
                if rep:
                    g = g.copy()
                    rng.shuffle(g)
                    w = "".join(g)
                n, h, bc = measure(w)
                if any(bc):
                    benches += 1
                    for b, num in zip(BENCH, bc):
                        counts[b] += num
                coverage += n
                hits += h
            rows.append(
                dict(
                    name=name,
                    odd=odd,
                    rep=rep,
                    tokens=len(words),
                    chars=chars,
                    covered=coverage,
                    oee=hits,
                    bench_words=benches,
                    **counts,
                )
            )
    save(root / (name + ".words"), rows)
    print(name, measure.cache_info(), flush=True)


if __name__ == "__main__":
    for j in range(int(sys.argv[2]), int(sys.argv[3]) + 1):
        run(Path(sys.argv[1]), j)
