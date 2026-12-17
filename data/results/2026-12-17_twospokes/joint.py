"""Propagate all possible vectors of i lengths as bit sets at once."""

import csv
from collections import defaultdict
import numpy as np
from transfer import ROOT, Path, material, steps, HOMES, deal, DRAWS, save, argparse, LENGTHS


def solve(text, options, prev, indices):
    size = 1 << len(indices)
    full = (1 << size) - 1
    short = {i: sum(1 << v for v in range(size) if v >> k & 1) for k, i in enumerate(indices)}
    pool = [{} for _ in range(len(text) + 1)]
    pool[0] = dict.fromkeys(range(68), (full, full))
    for i, edges in enumerate(options):
        if not pool[i]:
            continue
        for end, links in edges:
            for j, p, tags in links:
                paths = pool[i].get(prev[j][p])
                if paths:
                    x, y = paths
                    for a, t in tags:
                        s = short[i + a]
                        x &= s if t == 1 else full ^ s
                        y &= s if t == 2 else full ^ s
                    if x or y:
                        u, v = pool[end].get(j, (0, 0))
                        pool[end][j] = (u | x, v | y)
    x = y = 0
    for a, b in pool[-1].values():
        x |= a
        y |= b
    return (x, y), size


def run(out):
    texts, meta, segments = material()
    groups = defaultdict(list)
    by = defaultdict(list)
    for k, ((n, i), r) in enumerate(meta.items()):
        groups[r["page"], r["target"], r["unit"]].append(k)
        by[n].append((i, k))
    labels = np.array([r["short"] for r in meta.values()], dtype=np.int32)
    draws, live = deal(labels, groups.values())
    ys = np.vstack((labels, draws))
    with (out / "strips.tsv").open() as f:
        truth = {(int(r["home"]), int(r["strip"])): r for r in csv.DictReader(f, delimiter="\t")}
    print("sites", len(labels), "movable", sum(map(len, live)), "max lengths per strip", max(map(len, by.values())))
    counts = []
    results = []
    for h in HOMES:
        prev = steps(h, 0)[1]
        totals = np.zeros((len(ys), 2), dtype=int)
        some = np.zeros(2, dtype=int)
        every = np.zeros(2, dtype=int)
        relevant = np.zeros(2, dtype=int)
        for n, text in enumerate(texts):
            indices = [i for i, k in by[n]]
            assert indices == [i for i, w in enumerate(text) if w in LENGTHS]
            if not indices:
                totals += int(truth[h + 1, n + 1]["plain"])
                continue
            masks, size = solve(text, segments[n], prev, indices)
            picks = ys[:, [k for i, k in by[n]]] @ (1 << np.arange(len(indices)))
            row = truth[h + 1, n + 1]
            for k, mask in enumerate(masks):
                assert (mask >> int(picks[0])) & 1 == int(row[f"short{k+1}"])
                if not mask:
                    continue
                some[k] += 1
                if mask.bit_count() == size:
                    every[k] += 1
                    totals[:, k] += 1
                else:
                    ok = np.array([mask >> v & 1 for v in range(size)])
                    hits = ok[picks]
                    totals[:, k] += hits
                    relevant[k] += hits.max() != hits.min()
        for k in range(2):
            c = totals[:, k]
            counts.append(c)
            results.append(
                dict(
                    home=h + 1,
                    short=k + 1,
                    some=some[k],
                    every=every[k],
                    varies_under_deal=relevant[k],
                    observed=c[0],
                    null_mean=round(c[1:].mean(), 3),
                    p=(1 + sum(c[1:] >= c[0])) / len(c),
                )
            )
    maximum = np.max(counts, axis=0)
    print(
        "max",
        maximum[0],
        "mean",
        round(maximum[1:].mean(), 3),
        "p",
        (1 + sum(maximum[1:] >= maximum[0])) / len(maximum),
    )
    save(out / "joint.tsv", results)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=ROOT)
    run(parser.parse_args().out)
