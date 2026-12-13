"""Marked gaps versus idle transitions, a bare gallows, and fixed steps fitted on other pages."""

import sys

import numpy as np
from bench import evaluate, gap_edges, pattern
from mirror import fragments
from order_check import Fixed
from phase_order import run
from scipy.optimize import linear_sum_assignment
from shared import KEYS, machine

LABELS = ("ckh", "cth", "cph", "cfh")


def train(r, folds):
    values = list(evaluate(r, list(fragments()), 6))
    moves = sorted(gap_edges(r))
    for fold in [0, 1]:
        score = np.zeros((4, len(moves)), dtype=int)
        for (page, _, _), w, d, _ in values:
            if folds[page] != fold:
                score[LABELS.index(w)] += [int(i in d) for i in moves]
        _, ix = linear_sum_assignment(score, maximize=True)
        yield fold, [moves[i] for i in ix], moves[int(score.sum(axis=0).argmax())]


def graph(r, choice):
    m = Fixed(r)
    for s in r.history:
        for i, k in enumerate(choice):
            label = "ABCD"[i]
            if k == "idle":
                m.edges[s, label].append((label, s))
                continue
            for d in range(68) if k == "any" else [k]:
                (a, b, l), piece = r.step((0, *s), d)
                u = ((b - a) % 68, (l - a) % 68)
                if not piece and u in r.history:
                    m.edges[s, label].append((label, u))
    return m


def main():
    rows = list(fragments())
    folds = {page: i % 2 for i, page in enumerate(dict.fromkeys(l.split(".")[0] for l, s in rows))}
    rows = [
        (l.split(".")[0], "".join(pattern.sub(lambda m: "ABCD"[LABELS.index(m[0])], w) for w in s))
        for l, s in rows
        if any(pattern.search(w) for w in s)
    ]
    print("fragments markers", len(rows), sum(c.isupper() for l, x in rows for c in x))
    texts = [x for _, x in rows]
    bare = [x.translate(str.maketrans("ABCD", "ktpf")) for x in texts]
    for key in KEYS:
        r = machine(key)
        machines = [("idle", graph(r, ["idle"] * 4)), ("free", graph(r, ["any"] * 4)), ("step24", graph(r, [24] * 4))]
        for fold, distinct, common in train(r, folds):
            print(key, "held out", fold, distinct, common, flush=True)
            machines.extend(
                [("distinct" + str(fold), graph(r, distinct)), ("common" + str(fold), graph(r, [common] * 4))]
            )
        values = dict(run(sys.argv[1], [texts, bare], machines))
        out = {w: values[w][0] for w in ("idle", "free", "step24")}
        out["bare"] = values["idle"][1]
        for name in ["distinct", "common"]:
            out[name] = np.array([values[name + str(folds[l])][0, i] for i, (l, x) in enumerate(rows)])
        for label, x in out.items():
            print(
                key,
                label,
                int(x.sum()),
                "gain/loss vs idle",
                int((x & ~out["idle"]).sum()),
                int((~x & out["idle"]).sum()),
                flush=True,
            )
        print(
            "distinct vs common",
            int((out["distinct"] & ~out["common"]).sum()),
            int((out["common"] & ~out["distinct"]).sum()),
        )
        print("examples", [(l, x) for (l, x), yes in zip(rows, out["free"] & ~out["idle"]) if yes][:2])


if __name__ == "__main__":
    main()
