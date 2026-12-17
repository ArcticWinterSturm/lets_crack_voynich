"""Fit one tree per visible start cue, and condition the random deals on page side."""

from collections import defaultdict, Counter
from statistics import median
from random import Random
import numpy as np
from capacity import ROOT, Path, argparse, books, runs, contacts, split, clipped, save, fit


def sites(book):
    for group in runs(book):
        seq = list(contacts(group, "all"))
        base = split([(z, w) for z, w, *_ in seq], "repeat", "unit", "unit")
        assert all(z == w for z, w in base)
        loc = group[0]["locus"]
        i = 0
        q = 0
        for z, w, pos, u in seq:
            if z == "qo" and i + 1 < len(base):
                assert base[i][0] == "qo"
                prev = "-" if i == 0 else base[i - 1][1]
                if prev == "qo":
                    prev = "o"
                cues = dict(
                    prev=prev,
                    qo2=q % 2,
                    qo4=q % 4,
                    step2=i % 2,
                    step4=i % 4,
                    line2=int(loc.split(".")[-1]) % 2,
                    word2=pos % 2,
                )
                tail = tuple(w for _, w in clipped(base[i + 1 :]))
                yield group[0]["page"], f"{loc}.{pos}/{u}", cues, tail
                q += 1
            i += len(w) if z == "e" else 1
        assert i == len(base)


def reconstruct(tails):
    lost = []

    def visit(ids, j):
        children = defaultdict(list)
        for i in ids:
            if len(tails[i]) > j:
                children[tails[i][j]].append(i)
        if len(children) <= 17:
            return [x for x in ids if len(tails[x]) == j] + [x for g in children.values() for x in visit(g, j + 1)]
        keep = []
        for w, viable in sorted(((w, visit(g, j + 1)) for w, g in children.items()), key=lambda x: (-len(x[1]), x[0]))[
            :17
        ]:
            keep.extend(viable)
        for i in ids:
            if len(tails[i]) == j:
                keep.append(i)
        return keep

    kept = set(visit(range(len(tails)), 0))
    allowed = defaultdict(set)
    for i in kept:
        for j, w in enumerate(tails[i]):
            allowed[tails[i][:j]].add(w)
    assert all(len(s) <= 17 for s in allowed.values())
    for i, t in enumerate(tails):
        if i not in kept:
            j = next(j for j, w in enumerate(t) if w not in allowed[t[:j]])
            assert len(allowed[t[:j]]) == 17
            lost.append((i, j))
    return lost


def build(tails):
    # Only a prefix with more than 17 distinct next contacts
    # before grouping can lose any observations after grouping.
    children = defaultdict(set)
    for t in tails:
        for i, w in enumerate(t):
            children[t[:i]].add(w)
    active = sorted((p for p, x in children.items() if len(x) > 17), key=lambda p: -len(p))
    print("active prefixes", [(p, len(children[p])) for p in active])
    prepared = []
    for p in active:
        index = {w: i for i, w in enumerate(sorted(children[p]))}
        j = len(p)
        ids = [i for i, t in enumerate(tails) if len(t) > j and t[:j] == p]
        parent = next((x for x in active if len(x) < j and x == p[: len(x)]), None)
        prepared.append((p, parent, index, np.array(ids), np.array([index[tails[i][j]] for i in ids])))
    return prepared


def score(prepared, labels):
    width = labels.max() + 1
    pending = defaultdict(list)
    for p, parent, index, ids, edges in prepared:
        cols = len(index)
        c = np.bincount(labels[ids] * cols + edges, minlength=width * cols).reshape(width, cols)
        cost = np.zeros(width, dtype=np.int64)
        for w, loss in pending[p]:
            c[:, index[w]] -= loss
            cost += loss
        cost += np.partition(c, cols - 17, axis=1)[:, : cols - 17].sum(axis=1)
        if parent is None:
            return int(cost.sum())
        pending[parent].append((p[len(parent)], cost))
    return 0


def run(out):
    detail = []
    summary = []
    excluded = []
    for sample, book in books():
        rows = list(sites(book))
        tails = [r[3] for r in rows]
        prepared = build(tails)
        lost = reconstruct(tails)
        for i, j in lost:
            page, loc, cues, t = rows[i]
            excluded.append(
                dict(sample=sample, start=loc, after=" ".join(t[:j]) or "-", rejected=t[j], tail=" ".join(t))
            )
        assert len(lost) == score(prepared, np.zeros(len(rows), dtype=int))
        print(sample, len(rows), "missed", len(lost), Counter(tails[i][j] for i, j in lost))
        data = defaultdict(list)
        for i, r in enumerate(rows):
            data[r[0]].append(i)
        keys = list(rows[0][2])
        labels = np.array([np.unique([r[2][k] for r in rows], return_inverse=True)[1] for k in keys])
        rng = Random(571)
        scores = []
        for r in range(1000 if sample == "agreement" else 1):
            order = list(range(len(rows)))
            if r:
                for ids in data.values():
                    for i, j in zip(ids, rng.sample(ids, len(ids))):
                        order[i] = j
            costs = [score(prepared, v) for v in labels[:, order]]
            if r < 2:
                for v, cost in zip(labels[:, order], costs):
                    groups = defaultdict(list)
                    for g, t in zip(v, tails):
                        groups[g].append(tuple((w, w) for w in t))
                    assert cost == sum(len(x) - fit(x, n=1)[1][1] for x in groups.values())
            scores.append(costs)
            detail.append(dict(sample=sample, draw=r, **dict(zip(keys, costs))))
        for j, k in enumerate(keys):
            print(sample, k, scores[0][j])
        if sample != "agreement":
            continue
        real, *null = scores
        med = [median(x) for x in zip(*null)]
        best = [max(a - b for a, b in zip(med, row)) for row in null]
        for j, k in enumerate(keys):
            gain = med[j] - real[j]
            summary.append(
                dict(
                    cue=k,
                    groups=len(set(labels[j])),
                    missed=real[j],
                    median=med[j],
                    gain=gain,
                    as_good=sum(r[j] <= real[j] for r in null),
                    any_as_good=sum(b >= gain for b in best),
                )
            )
            print(*summary[-1].values())
    save(out / "deals.tsv", detail)
    save(out / "cues.tsv", summary)
    save(out / "outliers.tsv", excluded)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out", type=Path, default=ROOT)
    run(p.parse_args().out)
