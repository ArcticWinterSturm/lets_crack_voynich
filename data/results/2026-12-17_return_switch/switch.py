"""One exceptional return. Mechanics, contact enumeration and calibration before manuscript scoring."""

from __future__ import annotations

import argparse
from collections import defaultdict
from functools import lru_cache
from pathlib import Path
import random
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "2026-12-16_return"))
from arrows import label, turn, LETTERS
from dial import N, Reader, bits, save, rotate

HOME = 31
ACTIVE = {s for s in range(N) if label(s, 1)}


@lru_cache(None)
def row(h, s):
    choices = {}
    for k in range(17):
        for p in range(k, N, 17):
            j = (s + p - h) % N
            if j not in ACTIVE or not (label(p, 3) or label(p, 4)):
                continue
            dr = {7: -1, 9: 1}.get(p)
            use3 = not label(p, 4) or (dr and label(j + dr, 1) == label(j, 1))
            piece = label(p, 3 if use3 else 4)
            assert piece
            choices[k] = (p, j, label(j, 1) + piece)
            break
    return choices


@lru_cache(None)
def safe(h, inverse):
    live = {
        s for s in ACTIVE if len(row(h, s)) == 17 and (not inverse or len({w for p, j, w in row(h, s).values()}) == 17)
    }
    while True:
        keep = {s for s in live if all(j in live for p, j, w in row(h, s).values())}
        if keep == live:
            return live
        live = keep


def mechanical(root):
    cells = []
    for s in sorted(ACTIVE):
        for k in range(17):
            p, j, w = row(HOME, s)[k]
            assert (p, j, w) == turn(s, k)[:3]
            for mode, h, b in (("normal", HOME, j), ("other", p, s), ("both", HOME, s)):
                choices = row(h, b)
                cells.append(
                    dict(
                        mode=mode,
                        start=s + 1,
                        letter=LETTERS[k],
                        selected=p + 1,
                        contact=j + 1,
                        output=w,
                        zero=int(p == HOME),
                        inner=h + 1,
                        outer=b + 1,
                        available=len(choices),
                        distinct=len({v[2] for v in choices.values()}),
                        sustainable=int(b in safe(h, False)),
                        decodable=int(b in safe(h, True)),
                    )
                )
    assert len(cells) == 2550
    save(root / "cells.tsv", cells)
    for mode in ("normal", "both", "other"):
        for zero in (0, 1):
            rows = [c for c in cells if c["mode"] == mode and c["zero"] == zero]
            print(
                mode,
                "zero",
                zero,
                "cells",
                len(rows),
                "next",
                sum(c["available"] == 17 for c in rows),
                "distinct",
                sum(c["distinct"] == 17 for c in rows),
                "sustainable",
                sum(c["sustainable"] for c in rows),
                "instant decode forever",
                sum(c["decodable"] for c in rows),
            )
            if mode != "other":
                assert all(c["decodable"] for c in rows)


class Check(Reader):
    def __init__(self, skip=True):
        super().__init__(skip, False)

    @lru_cache(None)
    def masks(self, a, b, c):
        starts = self.signature(a)[0]
        ends = self.signature(c)[1]
        normal = other = both = 0
        # After the first stroke the retained position is s. The second
        # contact (p,j) fixes h=s+p-j. The third requires the difference
        # h-j, p-s, or h-s depending on which disc has just returned.
        for j, ds in self.states(b):
            for d in bits(ds):
                homes = rotate(starts, d)
                normal |= homes & rotate(ends, j)
                if ends >> d & 1:
                    both |= homes
                p = (j + d) % N
                other |= rotate(starts & mirror(ends, p), d)
        assert normal == self.triple(a, b, c)
        return normal, other, both

    @lru_cache(None)
    def contacts(self, w):
        return {(p, j) for inputs, outputs in self.cuts(w) for p in bits(inputs) for j in bits(outputs)}

    def direct(self, a, b, c):
        reachable = defaultdict(set)
        for q, z in self.contacts(c):
            reachable[q].add(z)
        answers = [0, 0, 0]
        for s in {j for _, j in self.contacts(a)}:
            for p, j in self.contacts(b):
                h = (s + p - j) % N
                for i, (inner, outer) in enumerate(((h, j), (p, s), (h, s))):
                    if any((outer + q - inner) % N in dest for q, dest in reachable.items()):
                        answers[i] |= 1 << h
        return tuple(answers)


@lru_cache(None)
def mirror(ends, p):
    return sum(1 << ((p - d) % N) for d in bits(ends))


@lru_cache(None)
def emissions(h, s):
    return [
        (p, (s + p - h) % N, label((s + p - h) % N, 1) + label(p, r))
        for p in range(N)
        for r in (3, 4)
        if label((s + p - h) % N, 1) and label(p, r)
    ]


def controls(root):
    m = Check()
    rng = random.Random(556)
    panel = []
    for seed in range(32):
        known = unknown = 0
        for i in range(100):
            h = rng.randrange(N)
            _, s, a = rng.choice(emissions(h, rng.randrange(N)))
            p, j, b = rng.choice(emissions(h, s))
            for truth, (u, v) in enumerate(((h, j), (p, s))):
                _, _, c = rng.choice(emissions(u, v))
                masks = m.masks(a, b, c)
                assert masks[truth] >> h & 1
                if i < 3:
                    assert masks == m.direct(a, b, c)
                known += 1 - ((masks[1 - truth] >> h) & 1)
                unknown += masks[truth].bit_count() - masks[1 - truth].bit_count()
        panel.append(
            dict(panel=seed + 1, pairs=100, true_hits=200, wrong_hits=200 - known, unknown_contrast=unknown / 100)
        )
    save(root / "plants.tsv", panel)
    print(
        "known home true",
        6400,
        "wrong",
        sum(r["wrong_hits"] for r in panel),
        "unknown positive",
        sum(r["unknown_contrast"] > 0 for r in panel),
        "of 32",
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    root = parser.parse_args().out
    mechanical(root)
    controls(root)
