"""Fit a separate hidden change of the outer disc for five input positions."""

from __future__ import annotations

import argparse
import random
import sys
from functools import lru_cache
from itertools import product
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "2026-12-16_return"))
from dial import N, Reader, bits, corpus, discs, fragments, runs, save, sources
from vm_contacts import FLAGS, MOVES, steps

ROW = sources.wheel.row()
WHEEL = discs("unit").standing(0)
assert all(
    ROW[k + q * 17].text == x for k, x in zip(FLAGS, ("v", "@169;v", "@170;", "@171;", "@172;")) for q in range(4)
)
ZERO = (0,) * 17


@lru_cache(None)
def parts(r, i):
    a = fragments(WHEEL.on_spoke(i).get(r), True)
    return tuple((w, n) for n, words in enumerate(a) for w in words if "v" not in w and w.isalpha())


@lru_cache(None)
def combined(r, j, p):
    return tuple(sorted({a + b for a, x in parts(1, j) for b, y in parts(r, p) if x + y <= 1}))


def setup(moves, flags):
    out = list(ZERO)
    for k, i in zip(flags, moves):
        out[k] = MOVES[i]
    return tuple(out)


class Panel:
    def __init__(self, blocks, h):
        self.h = h
        self.prev = [steps(h, m)[1] for m in MOVES]
        self.reader = Reader(True, False)
        self.pairs = [(seq[i], seq[i + 1], f) for f, seq in blocks for i in range(len(seq) - 1)]
        self.triples = [(seq[i], seq[i + 1], seq[i + 2], f) for f, seq in blocks for i in range(len(seq) - 2)]
        self.folds = [sum(1 << i for i, (_, _, fold) in enumerate(self.pairs) if fold == f) for f in range(5)]
        self.masks = [[0] * len(MOVES) for _ in range(17)]
        for i, (a, b, _) in enumerate(self.pairs):
            begin = self.first(a)
            if not begin:
                continue
            for k, origins in enumerate(self.incoming(b)):
                for d, origin in enumerate(origins):
                    if origin & begin:
                        self.masks[k][d] |= 1 << i

    @lru_cache(None)
    def contacts(self, w):
        if "v" in w or not w.isalpha():
            return ()
        return tuple(sorted({(p, j) for x, y in self.reader.cuts(w) for p in bits(x) for j in bits(y)}))

    @lru_cache(None)
    def first(self, w):
        return sum(1 << j for j in {b for a, b in self.contacts(w)})

    @lru_cache(None)
    def incoming(self, w):
        mask = [[0] * len(MOVES) for _ in range(17)]
        for p, j in self.contacts(w):
            for d, prev in enumerate(self.prev):
                mask[p % 17][d] |= 1 << prev[j][p]
        return mask

    def covers(self, moves):
        mask = 0
        for k, m in enumerate(moves):
            mask |= self.masks[k][MOVES.index(m)]
        return mask

    @lru_cache(maxsize=60000)
    def triple(self, a, b, c, moves):
        first = self.first(a)
        valid = 0
        for k, mask in enumerate(self.incoming(c)):
            valid |= mask[MOVES.index(moves[k])]
        return any(
            valid >> j & 1 and first >> self.prev[MOVES.index(moves[p % 17])][j][p] & 1 for p, j in self.contacts(b)
        )

    def direct(self, words, moves):
        pos = set(range(N))
        for w in words:
            allowed = set(self.contacts(w))
            pos = {j for s in pos for p in range(N) if (p, j := (s + p - self.h + moves[p % 17]) % N) in allowed}
        return bool(pos)

    def evaluate(self, flags):
        const = 0
        for k in range(17):
            if k not in flags:
                const |= self.masks[k][0]
        best = [None] * 5
        for v in product(range(len(MOVES)), repeat=len(flags)):
            mask = const
            for k, d in zip(flags, v):
                mask |= self.masks[k][d]
            total = mask.bit_count()
            for f, m in enumerate(self.folds):
                held = (mask & m).bit_count()
                rank = (held - total, len(flags) - v.count(0), v)
                if best[f] is None or rank < best[f][0]:
                    best[f] = rank, held
        settings = [setup(v[0][2], flags) for v in best]
        pairs = sum(hit for rank, hit in best)
        triples = sum(self.triple(a, b, c, settings[f]) for a, b, c, f in self.triples)
        for i, (a, b, c, f) in enumerate(self.triples[::233]):
            assert self.direct([a, b, c], settings[f]) == self.triple(a, b, c, settings[f])
        orders = ["/".join(str(m[k]) for k in flags) or "none" for m in settings]
        return dict(pairs=pairs, triples=triples, assignments=" ".join(orders)), settings


def plant():
    rng = random.Random(558)
    truth = setup((1, 2, 3, 4, 5), FLAGS)
    h = 18
    blocks = []
    for i in range(1200):
        s = rng.randrange(N)
        seq = []
        for _ in range(3):
            while True:
                p = rng.randrange(N)
                j = (s + p - h + truth[p % 17]) % N
                candidates = combined(rng.choice((3, 4)), j, p)
                if candidates:
                    seq.append(max(candidates, key=lambda x: (len(x), x)))
                    s = j
                    break
        blocks.append((i % 5, seq))
    panel = Panel(blocks, h)
    actual, settings = panel.evaluate(FLAGS)
    print("planted", actual, "correct folds", settings.count(truth), "baseline", panel.evaluate(())[0])
    assert panel.covers(truth).bit_count() == 2400
    assert all(panel.triple(a, b, c, truth) for a, b, c, f in panel.triples)


def main(root):
    data = corpus("zl")
    groups = runs(data, Reader())
    blocks = [(g[0]["fold"], [t["word"] for t in g]) for g in groups]
    results = []
    for h in (18, 31):
        panel = Panel(blocks, h)
        assert len(panel.pairs) == 8095 and len(panel.triples) == 3726
        for tag, flags in (
            ("fixed", ()),
            ("numbered", FLAGS[1:]),
            *((str(i), tuple((k + i) % 17 for k in FLAGS)) for i in range(17)),
        ):
            r, settings = panel.evaluate(flags)
            results.append(dict(home=h + 1, rotation=tag, **r))
            if tag in ("fixed", "0", "numbered"):
                print(results[-1], flush=True)
            if tag == "0":
                for i, (a, b, f) in enumerate(panel.pairs):
                    if i % 211 == 0:
                        assert panel.direct([a, b], settings[f]) == bool(panel.covers(settings[f]) >> i & 1)
        for metric in ("pairs", "triples"):
            vals = [r[metric] for r in results[-17:]]
            print(h + 1, metric, "at least as high including original", sum(v >= vals[0] for v in vals), "of 17")
    save(root / "rotations.tsv", results)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    if args.out:
        main(args.out)
    else:
        plant()
