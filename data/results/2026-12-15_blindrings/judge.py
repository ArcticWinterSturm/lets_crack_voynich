"""Compare sealed fits against independent targets and odd-page words."""

from collections import Counter, defaultdict
from functools import lru_cache
import json, sys, random, math
from pathlib import Path
import numpy as np
from design import K, units, write, read, wheel

tokens = lru_cache(None)(units)


def packed(layout):
    result = []
    for k in K:
        phase, words = layout[k]
        size = sum(len(tokens(w)) for w in words)
        n = 0
        for w in words:
            length = len(tokens(w))
            result.append((k, w, (phase + 68 * (n + length / 2) / size) % 68))
            n += length
    return result


def drawn(mapping):
    data = wheel.rings()
    out = []
    for k in K:
        for i in data[k]:
            if i.kind == "word":
                middle = (i.start + ((i.end - i.start) % 360) / 2) % 360
                out.append((k, mapping.get((k, i.text), i.text), middle * 68 / 360))
    return out


def words_at(layout):
    cuts = {}
    for k in K:
        phase, words = layout[k]
        seq = []
        for w in words:
            t = tokens(w)
            seq.extend("".join(t[: i + 1] if k == 1 else t[i:]) for i in range(len(t)))
        cuts[k] = [seq[(2 * ((ray - phase) % 68) + 1) * len(seq) // 136] for ray in range(68)]
    return {cuts[1][r] + cuts[k][r] for r in range(68) for k in (3, 4)}


def neighbors(items):
    def edges(v):
        return {tuple(sorted(pair)) for pair in zip(v, v[1:] + v[:1])}

    return set.union(*(edges([i for i in sorted(items, key=items.get) if i[0] == k]) for k in K))


def pools(pairs):
    groups = defaultdict(list)
    for i, (k, w) in enumerate(pairs):
        groups[k, len(tokens(w))].append(i)
    return list(groups.values())


def perm(groups, rng):
    order = list(range(55))
    for g in groups:
        for i, j in zip(g, rng.sample(g, len(g))):
            order[i] = j
    return order


def locations(estimate, truths, keys):
    # A shift is a multiple of 0.5 of a row place. Count covered shifts per item.
    fit = np.array([estimate[x] for x in keys])
    target = np.array([[truth[x] for x in keys] for truth in truths])
    delta = (target[:, None, :] - np.array([1, -1])[None, :, None] * fit[None, None, :]) % 68
    scores = {}
    for radius in (0.5, 1.0, 1.5):
        d = np.zeros((len(truths), 2, 3, 136), int)
        for ri, k in enumerate(K):
            z = 2 * delta[:, :, [i for i, x in enumerate(keys) if x[0] == k]]
            a = np.ceil(z - 2 * radius - 1e-10).astype(int)
            hi = np.floor(z + 2 * radius + 1e-10).astype(int)
            for s in range(int(4 * radius + 1)):
                np.add.at(
                    d[:, :, ri, :],
                    (np.arange(len(truths))[:, None, None], np.arange(2)[None, :, None], (a + s) % 136),
                    a + s <= hi,
                )
        total = d.sum(axis=2)
        scores[radius] = total.max(axis=(1, 2))
        if radius == 1.0:
            scores["independent"] = d.max(axis=3).sum(axis=2).max(axis=1)
            side, idx = np.unravel_index(total[0].argmax(), total[0].shape)
            transform = (int(1 - 2 * side), idx / 2)
    return scores, transform


def chance(x):
    return sum(v >= x[0] for v in x) / len(x)


def evaluate(root, name, peak, serial):
    obs = json.loads((root / (name + ".json")).read_text())
    layout = {int(k): v for k, v in obs["order"].items()}
    tr = obs["train"]
    te = set(obs["test"])
    if "truth" in obs:
        target = packed({int(k): v for k, v in obs["truth"].items()})
    else:
        target = drawn({(k, w): v for k, w, v in obs.get("pairs", [])})
    predicted = packed(layout)
    cnt = Counter((k, w) for k, w, _ in predicted)
    assert cnt == Counter((k, w) for k, w, _ in target)
    keys = sorted(x for x, n in cnt.items() if n == 1)
    assert len(keys) == 51
    est = {(k, w): z for k, w, z in predicted if cnt[k, w] == 1}
    matches = neighbors(est)
    groups = pools([(k, w) for k, w, _ in target])
    rng = random.Random(533400 + serial)
    truths = []
    for j in range(200):
        ix = perm(groups, rng) if j else list(range(55))
        truths.append({(k, w): target[ix[i]][2] for i, (k, w, _) in enumerate(target) if cnt[k, w] == 1})
    loc, (side, shift) = locations(est, truths, keys)
    checks = []
    for k, w in keys:
        v = (side * est[k, w] + shift) % 68
        error = abs((v - truths[0][k, w] + 34) % 68 - 34)
        checks.append(
            dict(
                name=name,
                ring=k,
                text=w,
                estimate=est[k, w],
                aligned=v,
                target=truths[0][k, w],
                error=error,
                within=int(error <= 1 + 1e-9),
            )
        )
    assert sum(c["within"] for c in checks) == loc[1][0]
    groups = pools([(k, w) for k, w, _ in predicted])
    rng = random.Random(533500 + serial)
    trials = []
    for j in range(200):
        ix = perm(groups, rng) if j else list(range(55))
        dealt = {k: (layout[k][0], []) for k in K}
        for i, (k, _, _) in enumerate(predicted):
            dealt[k][1].append(predicted[ix[i]][1])
        words = words_at(dealt)
        if j == 0:
            assert abs(sum(math.log2(1 + tr.get(w, 0)) for w in words) - peak) < 1e-7
        trials.append(
            dict(
                name=name,
                trial=j,
                half=loc[0.5][j],
                hits=loc[1][j],
                wide=loc[1.5][j],
                independent=loc["independent"][j],
                adjacent=len(matches & neighbors(truths[j])),
                predicted=len(words),
                train=len(words & set(tr)),
                transfer=len(words & te),
                novel=len((words & te) - set(tr)),
            )
        )
    summary = dict(trials[0], side=side, shift=shift)
    for key in ("half", "hits", "wide", "independent", "adjacent", "transfer", "novel"):
        v = [t[key] for t in trials]
        summary[key + "_median"] = np.median(v[1:])
        summary[key + "_p"] = chance(v)
    summary["pass"] = int(
        summary["hits"] >= 13 and summary["hits_p"] <= 0.05 and summary["transfer_p"] <= 0.05
    )
    return summary, checks, trials


def main(root, group):
    summary = []
    checks = []
    trials = []
    for serial, row in enumerate(read(root / f"{group}_manifest.tsv")[::2]):
        s, c, t = evaluate(root, row["name"], float(row["peak"]), serial + (0 if group == "plant" else 8))
        summary.append(s)
        checks.extend(c)
        trials.extend(t)
        print(
            s["name"],
            *(
                s[k]
                for k in (
                    "hits",
                    "hits_p",
                    "independent",
                    "adjacent",
                    "transfer",
                    "transfer_p",
                    "novel",
                    "pass",
                )
            ),
            flush=True,
        )
    for label, rows in [("scores", summary), ("locations", checks), ("deals", trials)]:
        write(root / f"{group}_{label}.tsv", rows)


if __name__ == "__main__":
    main(Path(sys.argv[1]), sys.argv[2])
