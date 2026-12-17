"""One fixed inner contact per letter, with a forced outer qo overriding it."""

from collections import defaultdict
from functools import lru_cache
from math import prod
from pathlib import Path
import argparse
import sys

ROOT = Path(__file__).resolve().parent
OLD = ROOT.parent / "2026-12-17_qo_coverage"
sys.path.insert(0, str(OLD))
from qo_paths import ALL, LETTERS, cuts, raw, read, save, intervals
from writer17 import collision, segment, plant
from alphabet import steps

ODD = tuple(range(0, 68, 2))
START = 52


@lru_cache(None)
def inner(h):
    rows = [defaultdict(list) for _ in LETTERS]
    for p in sorted(ALL):
        if (p - h) % 2:
            continue
        for r in (3, 4):
            for w in cuts(p, r):
                rows[p % 17][raw(w)].append((p, r))
    return rows


def enumerate_keys(h):
    row = inner(h)
    order = sorted(range(17), key=lambda j: len(row[j]))
    cells = [""] * 17

    def visit(i):
        if i == 17:
            yield tuple(cells)
            return
        k = order[i]
        for w in sorted(row[k]):
            if w not in cells:
                cells[k] = w
                yield from visit(i + 1)
                cells[k] = ""

    yield from visit(0)


def move(h, key, s, k):
    p, r = inner(h)[k][key[k]][0]
    table = steps(h, 0)[0]
    j = table[s][p]
    if j == 18:
        p = (p + 34) % 68
        j = table[s][p]
        assert j == START
    if j == START:
        assert "QO" in cuts(j, 1)
        return "qo", p, 1, j
    return key[k], p, r, j


def encode(h, key, start, msg):
    s = start
    written = []
    for c in msg:
        w, p, r, s = move(h, key, s, LETTERS.index(c))
        written.append(w)
    return "".join(written)


def decode(h, key, start, units):
    s = start
    plain = []
    for w in units:
        k = (START - s + h) % 17 if w == "qo" else key.index(w)
        actual, p, r, s = move(h, key, s, k)
        if actual != w:
            return None
        plain.append(LETTERS[k])
    return "".join(plain)


def check(h, key, known):
    for s in ODD:
        outputs = set()
        for k in range(17):
            w, p, r, j = move(h, key, s, k)
            assert w in {raw(x) for x in cuts(j if r == 1 else p, r)}
            assert j % 2 == 0 and p % 17 == k and (s + p - h) % 68 == j
            assert (w == "qo") == ((s + k - h - START) % 17 == 0)
            outputs.add(w)
        assert len(outputs) == 17 and "qo" in outputs
    text = encode(h, key, START, known)
    assert decode(h, key, START, segment(key + ("qo",), text)) == known


def run(out):
    msg = plant(1200)
    records = []
    for h in (18, 31):
        keys = sorted(enumerate_keys(h))
        for key in keys:
            physical = prod(len(inner(h)[k][w]) for k, w in enumerate(key))
            clash = collision(key + ("qo",))
            if clash == "-":
                check(h, key, msg)
            records.append(
                dict(
                    id=len(records) + 1,
                    home=h + 1,
                    units=" ".join(key),
                    physical=physical,
                    single=int(not set(key) & {"te", "ke"}),
                    collision=clash,
                )
            )
        for mode in ("single", "extended"):
            group = [r for r in records if r["home"] == h + 1 and (mode == "extended" or r["single"])]
            good = [r for r in group if r["collision"] == "-"]
            print(
                h + 1,
                mode,
                "assignments",
                len(group),
                "physical",
                sum(r["physical"] for r in group),
                "joined",
                len(good),
                "joined physical",
                sum(r["physical"] for r in good),
                flush=True,
            )
    save(out / "keys.tsv", records)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out", type=Path, default=ROOT)
    run(p.parse_args().out)
