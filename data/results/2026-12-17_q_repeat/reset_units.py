"""Use identical nonoverlapping sites to compare six unit conventions."""

from collections import Counter
from itertools import product
from statistics import median
import numpy as np
from scipy.optimize import linear_sum_assignment
from gaps import ROOT, OLD, Path, LETTERS, K, GAPS, common, maximum, spell, read, save, fold, sources, argparse

L = 4
MODES = tuple(product(("q", "qo"), ("single", "length", "merged")))


def transform(seq, anchor, rule, partial=False):
    result = []
    i = 0
    while i < len(seq):
        c = seq[i]
        i += 1
        if anchor == "qo" and c == "q":
            if i == len(seq) and partial:
                break
            if seq[i : i + 1] == ("o",):
                c = "Q"
                i += 1
        elif c == "e" and rule != "single":
            start = i - 1
            while i < len(seq) and seq[i] == "e":
                i += 1
            if i == len(seq) and partial:
                break
            if rule == "length" and i - start > 1:
                c = "E" + str(i - start)
        result.append(c)
    return tuple(result)


def demand(out):
    rows = []
    for r in read(out, "selected.tsv"):
        if r["sample"] != "raw_all":
            continue
        raw = tuple(r["units"].split())
        a, b = raw[:-6], raw[-6:]
        if a not in list(map(tuple, GAPS)) or b[0] != "o":
            continue
        models = {}
        for anchor, rule in MODES:
            g = transform(a[int(anchor == "qo") :] + ("o",) * int(anchor == "qo"), anchor, rule)
            tail = transform(b[int(anchor == "qo") :], anchor, rule, True)
            if len(tail) < L:
                break
            assert len(g) >= L and g[-1] in ("q", "Q")
            models[anchor, rule] = (g, min(L, common(g, tail)))
        else:
            rows.append((r, models))
    record = []
    result = {}
    for mode in MODES:
        obs = {}
        for r, models in rows:
            g, k = models[mode]
            obs.setdefault(g, np.zeros(L + 1, dtype=np.int64))[k] += 1
            record.append(
                dict(
                    locus=r["locus"],
                    start=r["start"],
                    stop=r["stop"],
                    anchor=mode[0],
                    rule=mode[1],
                    gap=" ".join(g),
                    lcp=k,
                )
            )
        result[mode] = obs
    save(out / "paired_sites.tsv", record)
    return result


def supply(seq, d):
    n = len(seq) - d - L + 1
    code = np.zeros(n, dtype=np.int64)
    for j in range(d):
        code = code * K + seq[j : j + n]
    level = np.full(n, L, dtype=np.int8)
    for j in reversed(range(L)):
        level[seq[j : j + n] != seq[d + j : d + j + n]] = j
    ids, inv = np.unique(code, return_inverse=True)
    freq = np.bincount(inv * (L + 1) + level, minlength=len(ids) * (L + 1)).reshape(-1, L + 1)
    return ids, freq


def match(cache, raw, obs):
    leaves = {}
    scores = {}
    for g, need in obs.items():
        cut = 1 + max(common(g, h) for h in obs if h != g)
        assert cut <= len(g) and cut <= 5
        p = g[:cut]
        leaves[p] = g
        ids, freq = cache[len(g)]
        values = np.minimum(freq, need).sum(axis=1)
        scores[p] = np.zeros(K**cut, dtype=np.int32)
        np.maximum.at(scores[p], ids // K ** (len(g) - cut), values)

    def children(p):
        return sorted({g[: len(p) + 1] for g in leaves if g[: len(p)] == p and len(g) > len(p)})

    def forward(p):
        if p not in leaves:
            scores[p] = maximum([forward(child) for child in children(p)], K)
        return scores[p]

    best = int(forward(())[0])
    witnesses = {}

    def back(p, index):
        if p in leaves:
            g = leaves[p]
            ids, freq = cache[len(g)]
            factor = K ** (len(g) - len(p))
            a, b = ids.searchsorted([factor * index, factor * (index + 1)])
            code = index * factor if a == b else ids[a + np.minimum(freq[a:b], obs[g]).sum(axis=1).argmax()]
            word = spell(code, len(g))
            seen = Counter()
            j = raw.find(word)
            while 0 <= j <= len(raw) - len(word) - L:
                seen[common(raw[j : j + L], raw[j + len(word) : j + len(word) + L])] += 1
                j = raw.find(word, j + 1)
            exact = sum(min(int(v), seen[i]) for i, v in enumerate(obs[g]))
            assert exact == scores[p][index]
            witnesses[g] = (word, exact)
        else:
            cs = children(p)
            a, b = linear_sum_assignment(np.array([scores[c].reshape(-1, K)[index] for c in cs]), maximize=True)
            for i, j in zip(a, b):
                back(cs[i], index * K + int(j))

    back((), 0)
    assert sum(n for w, n in witnesses.values()) == best
    for g in obs:
        for h in obs:
            assert common(g, h) == common(witnesses[g][0], witnesses[h][0])
    return witnesses


def plant(models):
    # Literal substitution preserves every divergence. Use one artificial
    # source occurrence for every required class instance, including full ties.
    for obs in models.values():
        alphabet = sorted(set(x for g in obs for x in g))
        parts = []
        for g, need in obs.items():
            w = "".join(LETTERS[alphabet.index(x)] for x in g)
            for j, n in enumerate(need):
                parts.extend([w + w[:j] + LETTERS[-1] * (L - j)] * int(n))
        raw = "".join(parts)
        seq = np.array([LETTERS.index(x) for x in raw])
        table = {d: supply(seq, d) for d in set(map(len, obs))}
        assert all(score == sum(obs[g]) for g, (w, score) in match(table, raw, obs).items())
    print("planted models", len(models))


def run(out):
    models = demand(out)
    plant(models)
    report = []
    ledger = []
    for info in read(OLD, "ranges.tsv"):
        if info["sample"] != "zl":
            continue
        name = info["book"]
        lang = name.split("_")[0]
        seq = np.array(fold(next(b for b in sources.corpora.texts(lang) if b.name == name), lang))
        raw = "".join(LETTERS[j] for j in seq)
        cache = {d: supply(seq, d) for d in {len(g) for obs in models.values() for g in obs}}
        for (anchor, rule), obs in models.items():
            witnesses = match(cache, raw, obs)
            sites = sum(int(n.sum()) for n in obs.values())
            missed = sites - sum(v for w, v in witnesses.values())
            if (anchor, rule) == MODES[0]:
                baseline = missed
            report.append(
                dict(
                    book=name,
                    anchor=anchor,
                    rule=rule,
                    sites=sites,
                    types=len(obs),
                    missed=missed,
                    change=missed - baseline,
                )
            )
            for g, (w, v) in witnesses.items():
                ledger.append(
                    dict(
                        book=name,
                        anchor=anchor,
                        rule=rule,
                        gap=" ".join(g),
                        sites=int(obs[g].sum()),
                        witness=w,
                        matched=v,
                    )
                )
    save(out / "variants.tsv", report)
    save(out / "assignments.tsv", ledger)
    for anchor, rule in MODES:
        sub = [r for r in report if (r["anchor"], r["rule"]) == (anchor, rule)]
        print(
            anchor,
            rule,
            sub[0]["sites"],
            sub[0]["types"],
            min((r["missed"], r["book"]) for r in sub),
            "median change",
            median(r["change"] for r in sub),
            "better",
            sum(r["change"] < 0 for r in sub),
        )


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out", type=Path, default=ROOT)
    run(p.parse_args().out)
