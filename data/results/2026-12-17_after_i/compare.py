"""Conditional exchangeability, transfer and sensitivity of the six-command screen."""

import argparse
import csv
from collections import defaultdict
from pathlib import Path
import numpy as np
from seam import MOVES, READERS, ROOT, UNIT, name, save

DRAWS = 1999
N = len(MOVES)
R = len(READERS)


def strata(rows, back, seam):
    by = defaultdict(list)
    for i, r in enumerate(rows):
        extra = UNIT.findall(r["first" if back else "second"])[-1 if back else 0] if seam else ""
        by[r["page"], r["target"], extra].append(i)
    return list(by.values())


def deal(labels, groups):
    rng = np.random.default_rng(559)
    draws = np.broadcast_to(labels, (DRAWS, len(labels))).copy()
    live = []
    for group in groups:
        count = int(labels[group].sum())
        if count and count < len(group):
            live.append(group)
            ranks = rng.random((DRAWS, len(group))).argsort(axis=1)
            draws[:, group] = ranks < count
            assert np.all(draws[:, group].sum(axis=1) == count)
    return draws, live


def selected(short, total):
    long = total - short
    shared = int(total.argmax())
    if total[shared] == short.max() + long.max():
        return shared, shared, shared
    return int(short.argmax()), int(long.argmax()), shared


def predict(table, labels, folds, back, details):
    scores = np.zeros(2, dtype=int)
    for f in range(5):
        train = folds != f
        count = table[train].sum(axis=0)
        s, l, u = selected(labels[train] @ table[train], count)
        held = table[~train]
        short = labels[~train].astype(bool)
        hits = int(held[short, s].sum() + held[~short, l].sum())
        single = int(held[:, u].sum())
        scores += [hits, single]
        details.append(
            dict(reader=back, fold=f, short=MOVES[s], long=MOVES[l], shared=MOVES[u], hits=hits, single=single)
        )
    return list(scores)


def gain(counts, total):
    return counts.max(axis=-1) + (total - counts).max(axis=-1) - total.max(axis=-1)


def analyze(root, back, seam, summary, details):
    with (root / ("before.tsv" if back else "after.tsv")).open() as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    labels = np.array([int(x["short"]) for x in rows], dtype=float)
    folds = np.array([int(x["fold"]) for x in rows])
    masks = np.array([[int(row[name(*reader)]) for reader in READERS] for row in rows])
    table = ((masks[:, :, None] >> np.arange(N)) & 1).astype(float)
    total = table.sum(axis=0)
    groups = strata(rows, back, seam)
    draws, live = deal(labels, groups)

    def score(y):
        return (y @ table.reshape(len(rows), -1)).reshape(-1, R, N)

    null = gain(score(draws), total)
    maximum = null.max(axis=1)
    actual = score(labels)[0]
    observed = gain(actual, total)
    kind = "before" if back else "after+first" if seam else "after"
    print(kind, "n", len(rows), "short", int(labels.sum()), "movable", sum(map(len, live)), "in", len(live), "groups")
    for k, reader in enumerate(READERS):
        s, l, u = selected(actual[k], total[k])
        useful = [g for g in live if len(set(masks[g, k])) > 1]
        varied = sum(len(g) for g in useful)
        splits = np.logical_and(masks[:, k] > 0, masks[:, k] < (1 << N) - 1)
        apply = predict(table[:, k, :], labels, folds, kind + "_" + name(*reader), details) if not seam else ["-", "-"]
        summary.append(
            dict(
                test=kind,
                reader=name(*reader),
                n=len(rows),
                any=int((masks[:, k] > 0).sum()),
                partial=int(splits.sum()),
                mixed_sites=sum(map(len, live)),
                varied_sites=varied,
                varied_groups=len(useful),
                shared=MOVES[u],
                short=MOVES[s],
                long=MOVES[l],
                base=int(total[k, u]),
                gain=int(observed[k]),
                held_both=apply[0],
                held_shared=apply[1],
                null_mean=round(null[:, k].mean(), 3),
            )
        )

    def report(o):
        return (
            int(o),
            round(float(maximum.mean()), 3),
            int(np.quantile(maximum, 0.95, method="higher")),
            (1 + int(np.sum(maximum >= o))) / (DRAWS + 1),
        )

    print("gain across readers", list(map(int, observed)), "max, null mean, p95, p", report(observed.max()))
    if not back and not seam:
        k = READERS.index((18, True))
        delta = table[:, k, MOVES.index(17)] - table[:, k, 0]
        rng = np.random.default_rng(2559)
        fav = labels.copy()
        for g in live:
            count = int(labels[g].sum())
            order = np.argsort(delta[g] + rng.random(len(g)) * 0.5)
            fav[g] = 0
            fav[np.array(g)[order[-count:]]] = 1
            assert fav[g].sum() == count
        fixed = total[k, 0] + fav @ delta
        print(
            "favourable deal, assigned +17 / 0",
            int(fixed),
            "vs shared",
            int(total[k].max()),
            "max, null mean, p95, p",
            report(gain(score(fav), total).max()),
        )
    return dict(
        test=kind,
        observed=report(observed.max())[0],
        null_mean=report(observed.max())[1],
        q95=report(observed.max())[2],
        p=report(observed.max())[3],
    )


def run(root):
    summary, details = [], []
    controls = [analyze(root, b, s, summary, details) for b, s in ((False, False), (False, True), (True, False))]
    save(root / "summary.tsv", summary)
    save(root / "controls.tsv", controls)
    save(root / "folds.tsv", details)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=ROOT)
    run(parser.parse_args().out)
