"""Diagnose the selected inner-return advantage using an exact within-run expectation."""

from __future__ import annotations

import argparse
from collections import defaultdict
from itertools import permutations
from pathlib import Path
import numpy as np
from box import sources
from dial import N, Reader, bits, sums, runs, save, corpus
from pairs import membership


def fits(real: np.ndarray, expected: np.ndarray) -> dict:
    training = real.sum(0) - real
    ties = training == training.max(1, keepdims=True)
    total = lambda a: float(((a * ties).sum(1) / ties.sum(1)).sum())
    return dict(
        held=round(total(real), 7),
        expected=round(total(expected), 7),
        excess=round(total(real - expected), 7),
        best=int(real.sum(0).max()),
        place=int(real.sum(0).argmax()) + 1,
    )


class Test:
    def __init__(self, blocks: list):
        self.blocks = blocks
        self.reader = Reader(outer=False)
        self.words = sorted({x["word"] for b in blocks for x in b})
        self.index = {w: i for i, w in enumerate(self.words)}
        self.rows = [x for b in blocks for x in b]
        self.ids = np.array([self.index[x["word"]] for x in self.rows])
        self.ends = [self.reader.states(w) for w in self.words]
        self.width = len(self.words)
        self.keys = defaultdict(int)
        self.pair_indices = []
        self.run_indices = []
        self.weights = []
        self.folds = []
        self.fixed = []
        self.rev = []
        offset = 0
        for seq, block in enumerate(blocks):
            indices = np.arange(len(block)) + offset
            self.run_indices.append(indices)
            for i, j in permutations(indices, 2):
                k = self.ids[i] * self.width + self.ids[j]
                if k not in self.keys:
                    self.keys[k] = len(self.keys)
                self.pair_indices.append(self.keys[k])
                self.weights.append(1 / len(block))
                self.folds.append(block[0]["fold"])
                self.fixed.append(int(j == i + 1))
                self.rev.append(int(i == j + 1))
            offset += len(block)
        self.pick = np.array([divmod(k, self.width) for k in self.keys])
        self.indices = np.array(self.pair_indices)
        self.fold = np.array(self.folds)
        self.table = np.zeros(self.width**2, dtype=np.int32)
        self.table[list(self.keys)] = np.arange(len(self.keys))
        self.agg = np.zeros((3, 5, len(self.keys)))
        for k, weights in enumerate((self.fixed, self.weights, self.rev)):
            np.add.at(self.agg[k], (self.fold, self.indices), weights)

    def layout(self, inner: np.ndarray, outer: np.ndarray) -> np.ndarray:
        finish, delta = [], []
        for ends in self.ends:
            m = d = 0
            for j, diff in ends:
                b = int(outer[j])
                m |= 1 << b
                for k in bits(diff):
                    d |= 1 << ((int(inner[(k + j) % N]) - b) % N)
            finish.append(m)
            delta.append(d)
        return membership([sums(finish[i], delta[j]) for i, j in self.pick])

    def actual(self) -> tuple:
        lookup = membership([self.reader.pair(self.words[a], self.words[b]) for a, b in self.pick])
        assert np.array_equal(lookup, self.layout(np.arange(N), np.arange(N)))
        return lookup, self.agg @ lookup

    def shuffle(self, kind: str, lookup: np.ndarray, n: int) -> dict:
        rng = np.random.default_rng(1555)
        groups = defaultdict(list)
        for indices in self.run_indices:
            split = defaultdict(list)
            for i in indices:
                w = self.rows[i]["word"]
                if kind == "inside" and i in (indices[0], indices[-1]):
                    continue
                key = (
                    w.endswith("dy") if kind in ("dy", "shape") else False,
                    w.startswith("qok") if kind == "shape" else False,
                )
                split[key].append(i)
            for v in split.values():
                if len({self.ids[j] for j in v}) > 1:
                    groups[len(v)].append(v)
        sources = np.concatenate([idx[:-1] for idx in self.run_indices])
        folds = np.array([self.rows[j]["fold"] for j in sources])
        ref, _, _ = self.agg @ lookup
        observed = fits(ref, ref)["held"]
        vals, hold = [], []
        for start in range(0, n, 25):
            batch = np.tile(self.ids, (min(n - start, 25), 1))
            for g in groups.values():
                idx = np.array(g)
                batch[:, idx] = rng.permuted(batch[:, idx], axis=2)
            pair = self.table[batch[:, sources] * self.width + batch[:, sources + 1]]
            vals.extend(lookup[pair, 18].sum(1))
            if start < 500:
                per = np.stack([lookup[pair[:, folds == f]].sum(axis=1, dtype=np.int32) for f in range(5)], axis=1)
                train = per.sum(1)[:, None, :] - per
                top = train == train.max(2, keepdims=True)
                hold.extend(((per * top).sum(2) / top.sum(2)).sum(1))
        hold = np.array(hold[:499])
        vals = np.array(vals)
        return dict(
            control=kind,
            slots=len(self.ids),
            movable=sum(k * len(g) for k, g in groups.items()),
            actual19=int(ref[:, 18].sum()),
            mean19=round(vals.mean(), 5),
            sd19=round(vals.std(), 5),
            ge19=int(sum(vals >= ref[:, 18].sum())),
            n19=n,
            held=observed,
            mean_held=round(hold.mean(), 5),
            ge_held=int(sum(hold >= observed - 1e-8)),
            n_held=len(hold),
        )

    def contributions(self, lookup: np.ndarray, hands: dict) -> list:
        sums_by_group = defaultdict(lambda: [0, 0.0])
        call = lookup[:, 18]
        for block in self.blocks:
            for i, j in permutations(range(len(block)), 2):
                a, b = block[i]["word"], block[j]["word"]
                k = self.keys[self.index[a] * self.width + self.index[b]]
                if not call[k]:
                    continue
                tags = (
                    ("hand", hands[block[0]["page"]]),
                    ("left", a),
                    ("right", b),
                    ("pair", a + " " + b),
                    ("qok", "yes" if a.startswith("qok") or b.startswith("qok") else "no"),
                    ("dy", str(int(a.endswith("dy"))) + str(int(b.endswith("dy")))),
                )
                for kind, key in tags:
                    row = sums_by_group[kind, key]
                    row[0] += int(j == i + 1)
                    row[1] += 1 / len(block)
                for pos, slots in (("first", 1), ("other", len(block) - 2)):
                    row = sums_by_group["position", pos]
                    row[0] += int(j == i + 1 and (i == 0) == (pos == "first"))
                    row[1] += slots / (len(block) * (len(block) - 1))
        return [
            dict(kind=k, value=v, hits=a, expected=round(b, 7), delta=round(a - b, 7))
            for (k, v), (a, b) in sorted(sums_by_group.items(), key=lambda item: (item[0][0], item[1][1] - item[1][0]))
        ]


def layouts(test: Test, root: Path) -> None:
    rng = np.random.default_rng(2555)
    options = []
    for perm in permutations((1, 2, 3)):
        idx = np.arange(68).reshape(4, 17)[[0, *perm]].ravel()
        options.append(("0" + "".join(str(v) for v in perm), np.argsort(idx)))
    rows = []
    for i, (a, x) in enumerate(options):
        for j, (b, y) in enumerate(options):
            real, expected, _ = test.agg @ test.layout(x, y)
            rows.append(dict(kind="quarters", trial=6 * i + j, inner=a, outer=b, **fits(real, expected)))
    assert rows[0]["held"] == 5319
    for i in range(199):
        real, expected, _ = test.agg @ test.layout(rng.permutation(N), rng.permutation(N))
        rows.append(dict(kind="spokes", trial=i, inner="-", outer="-", **fits(real, expected)))
    save(root / "layouts.tsv", rows)
    for k in ("held", "excess"):
        for subset in (rows[:36], rows[36:]):
            vals = np.array([r[k] for r in subset])
            print(k, rows[0][k], "mean", round(vals.mean(), 3), "ge", sum(vals >= rows[0][k]), "of", len(vals))


def main(root: Path) -> None:
    zl, it = corpus("zl"), corpus("it")
    hands = {line[0].page: line[0].hand for line in sources.pages("zl").lines()}
    outputs, tests, projections = [], [], []
    for name, data, other in (("zl", zl, None), ("it", it, None), ("agree", zl, it)):
        test = Test(runs(data, Reader(outer=False), other))
        lookup, (real, expected, rev) = test.actual()
        for h in range(N):
            outputs.append(
                dict(
                    sample=name,
                    place=h + 1,
                    hits=int(real[:, h].sum()),
                    reverse=int(rev[:, h].sum()),
                    expected=round(expected[:, h].sum(), 6),
                    delta=round((real - expected)[:, h].sum(), 6),
                )
            )
        for direction, hist in (("forward", real), ("reverse", rev)):
            projections.append(dict(sample=name, direction=direction, **fits(hist, expected)))
        if name == "zl":
            save(root / "contributions.tsv", test.contributions(lookup, hands))
            for control in ("free", "inside", "dy", "shape"):
                tests.append(test.shuffle(control, lookup, 1999 if control == "free" else 499))
            assert abs(tests[0]["mean19"] - expected[:, 18].sum()) < 3
            layouts(test, root)
    save(root / "positions.tsv", outputs)
    save(root / "restricted.tsv", tests)
    save(root / "direction.tsv", projections)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    main(parser.parse_args().out)
