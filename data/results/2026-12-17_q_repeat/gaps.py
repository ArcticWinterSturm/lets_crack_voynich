"""Find the best common-prefix-preserving assignment for six frequent gaps."""

from collections import Counter
from itertools import permutations
from scipy.optimize import linear_sum_assignment
import numpy as np
from reset_pairs import ROOT, OLD, W, LETTERS, fold, sources, read, save, argparse, Path, lcp

GAPS = ("okeedyq", "okedyq", "okeeyq", "oteedyq", "okeyq", "otedyq")
SAMPLES = ("zl", "agreement", "raw_all")
K = len(LETTERS)


def common(a, b):
    return next((i for i, (x, y) in enumerate(zip(a, b)) if x != y), min(len(a), len(b)))


# Stop each path just after the last fork. Within that subtree only the best leaf matters.
CUT = {g: max(common(g, h) for h in GAPS if h != g) + 1 for g in GAPS}
LEAVES = {g[: CUT[g]]: g for g in GAPS}


def children(prefix):
    return sorted({g[: len(prefix) + 1] for g in LEAVES if g.startswith(prefix) and len(g) > len(prefix)})


def demands(out, sample):
    data = read(out, "selected.tsv" if sample == "raw_all" else "sites.tsv")
    req = {g: Counter() for g in GAPS}
    for row in data:
        if row["sample"] != sample:
            continue
        w = tuple(row["units"].split())
        gap = w[:-W]
        g = "".join(gap)
        if g in req and gap == tuple(g):
            req[g][lcp(w, len(g))] += 1
    return {g: np.array([req[g][j] for j in range(W + 1)]) for g in GAPS}


def candidates(a, d, k=K):
    # Each input prefix is a base k integer. Classes refer to matching
    # letters immediately after the two q positions.
    n = len(a) - d - W + 1
    code = np.zeros(n, dtype=np.int64)
    for j in range(d):
        code = code * k + a[j : j + n]
    overlap = np.full(n, W, dtype=np.int8)
    for j in reversed(range(W)):
        overlap[a[j : j + n] != a[d + j : d + j + n]] = j
    ids, inv = np.unique(code, return_inverse=True)
    freq = np.bincount(inv * (W + 1) + overlap, minlength=len(ids) * (W + 1)).reshape(-1, W + 1)
    assert freq.sum() == n
    return ids, freq


def compress(ids, g, weights, k=K):
    n = CUT[g]
    pref = ids // (k ** (len(g) - n))
    result = np.zeros(k**n, dtype=np.int32)
    np.maximum.at(result, pref, weights)
    return result


def maximum(values, k):
    # For each parent, choose distinct input letters for child paths.
    # A missing leaf has weight zero. Width >= fanout so zero-weight
    # paths can be assigned spare letters without affecting the score.
    if len(values) == 1:
        return values[0].reshape(-1, k).max(axis=1)
    grid = [v.reshape(-1, k) for v in values]
    m = len(grid)
    best = [np.zeros(len(grid[0]), dtype=np.int32) for i in range(1 << m)]
    for j in range(k):
        for mask in reversed(range(1, 1 << m)):
            for t, row in enumerate(grid):
                if mask & (1 << t):
                    np.maximum(best[mask], best[mask ^ (1 << t)] + row[:, j], out=best[mask])
    return best[-1]


def optimize(leaves, k=K):
    nodes = dict(leaves)

    def visit(prefix):
        if prefix not in nodes:
            nodes[prefix] = maximum([visit(c) for c in children(prefix)], k)
        return nodes[prefix]

    score = int(visit("")[0])
    chosen = {}

    def back(prefix, index):
        if prefix in LEAVES:
            chosen[LEAVES[prefix]] = (index, int(nodes[prefix][index]))
            return
        cs = children(prefix)
        table = np.array([nodes[c].reshape(-1, k)[index] for c in cs])
        rows, cols = linear_sum_assignment(table, maximize=True)
        for i, j in zip(rows, cols):
            back(cs[i], index * k + int(j))

    back("", 0)
    assert sum(v for i, v in chosen.values()) == score
    return score, chosen


def brute(leaves, k):
    def go(p, idx):
        if p in leaves:
            return leaves[p][idx]
        cs = children(p)
        return max(sum(go(c, idx * k + j) for c, j in zip(cs, js)) for js in permutations(range(k), len(cs)))

    return go("", 0)


def test():
    rng = np.random.default_rng(564)
    for _ in range(40):
        leaves = {p: rng.integers(0, 20, size=3 ** len(p), dtype=np.int32) for p in LEAVES}
        assert optimize(leaves, 3)[0] == brute(leaves, 3)
    print("exhaustive small assignments", 40)


def spell(value, n):
    text = ""
    for _ in range(n):
        value, r = divmod(int(value), K)
        text = LETTERS[r] + text
    return text


def replay(text, w, need):
    i = text.find(w)
    freq = Counter()
    while 0 <= i <= len(text) - len(w) - W:
        freq[lcp(text[i : i + len(w) + W], len(w))] += 1
        i = text.find(w, i + 1)
    return sum(min(int(v), freq[j]) for j, v in enumerate(need))


def compare(a, req):
    raw = "".join(LETTERS[j] for j in a)
    cache = {d: candidates(a, d) for d in set(map(len, GAPS))}
    leaves = {}
    scores = {}
    for g, need in req.items():
        ids, freq = cache[len(g)]
        values = np.minimum(freq, need).sum(axis=1)
        leaves[g[: CUT[g]]] = compress(ids, g, values)
        scores[g] = dict(
            sites=int(need.sum()), free=min(int(need.sum()), int(freq.sum(axis=1).max())), local=int(values.max())
        )
    best, chosen = optimize(leaves)
    for g, (prefix, weight) in chosen.items():
        ids, freq = cache[len(g)]
        factor = K ** (len(g) - CUT[g])
        start, stop = ids.searchsorted([prefix * factor, (prefix + 1) * factor])
        if start == stop:
            assert weight == 0
            code = prefix * factor
        else:
            values = np.minimum(freq[start:stop], req[g]).sum(axis=1)
            code = int(ids[start + values.argmax()])
        w = spell(code, len(g))
        assert replay(raw, w, req[g]) == weight
        scores[g].update(joint=weight, witness=w)
    for g in GAPS:
        for h in GAPS:
            assert common(g, h) == common(scores[g]["witness"], scores[h]["witness"])
    assert sum(v["joint"] for v in scores.values()) == best
    return scores


def run(out, lang, mode):
    test()
    reqs = {name: demands(out, name) for name in SAMPLES}
    ledger = []
    for info in read(OLD, "ranges.tsv"):
        name = info["book"]
        if info["sample"] != "zl" or not name.startswith(lang + "_"):
            continue
        seq = fold(next(b for b in sources.corpora.texts(lang) if b.name == name), lang)
        if mode == "equal":
            seq = seq[:131500]
        for sample, req in reqs.items():
            scores = compare(np.array(seq, dtype=np.int64), req)
            for g, row in scores.items():
                ledger.append(dict(book=name, mode=mode, sample=sample, gap=g, **row))
        print("checked", name, flush=True)
    save(out / f"gaps_{lang}_{mode}.tsv", ledger)


def gather(out):
    data = [
        r for mode in ("whole", "equal") for lang in ("latin", "italian") for r in read(out, f"gaps_{lang}_{mode}.tsv")
    ]
    save(out / "gaps.tsv", data)
    summary = []
    for name, mode, sample in sorted({(r["book"], r["mode"], r["sample"]) for r in data}):
        rows = [r for r in data if (r["book"], r["mode"], r["sample"]) == (name, mode, sample)]
        assert len(rows) == len(GAPS)
        sites = sum(int(r["sites"]) for r in rows)
        miss = {k: sites - sum(int(r[k]) for r in rows) for k in ("free", "local", "joint")}
        assert 0 <= miss["free"] <= miss["local"] <= miss["joint"]
        summary.append(dict(book=name, mode=mode, sample=sample, sites=sites, **miss))
    assert len(summary) == 126
    save(out / "gap_totals.tsv", summary)
    for mode in ("whole", "equal"):
        for sample in SAMPLES:
            rows = [r for r in summary if r["sample"] == sample and r["mode"] == mode]
            print(
                mode,
                sample,
                rows[0]["sites"],
                {k: min(r[k] for r in rows) for k in ("free", "local", "joint")},
                min((r["joint"], r["book"]) for r in rows)[1],
            )


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out", type=Path, default=ROOT)
    p.add_argument("--lang", choices=("latin", "italian"))
    p.add_argument("--mode", choices=("whole", "equal"), default="whole")
    args = p.parse_args()
    if args.lang:
        run(args.out, args.lang, args.mode)
    else:
        gather(args.out)
