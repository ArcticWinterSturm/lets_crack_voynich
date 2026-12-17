"""Forced use of a sector over all maximum-coverage assignments."""

import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import min_weight_full_bipartite_matching
from snap import ROOT, Path, contacts, corpus, save, Counter, argparse, N


def samples(z, it):
    for sample in ("zl", "agreement"):
        text = Counter()
        for loc, row in z.items():
            alt = it.get(loc, [])
            for j, t in enumerate(row):
                w = t["word"]
                if not t["clean"]:
                    continue
                if sample == "agreement" and (j >= len(alt) or not alt[j]["clean"] or alt[j]["word"] != w):
                    continue
                text[w] += 1
        for label in ("q", "other"):
            yield sample, label, {w: n for w, n in text.items() if w.startswith("q") == (label == "q")}


def examine(name, label, cnt):
    # A table slot is (relative start, input letter), not the
    # physical pair: quarter-separated pairs may compete for it.
    options = {w: sorted({(j - p) % N * 17 + p % 17 for p, j in contacts(w)}) for w in cnt if contacts(w)}
    words = sorted(options)
    n = len(words)
    k = N * 17
    freq = np.array([cnt[w] for w in words], dtype=np.int64)
    owner = np.repeat(np.arange(n), [len(options[w]) for w in words])
    slots = np.array([s for w in words for s in options[w]])
    unit = slots // 17
    weights = freq[owner]
    scale = int(freq.sum() + 1)

    def optimum(edge_weights):
        mat = csr_matrix(
            (
                np.r_[edge_weights + 1, np.ones(n, dtype=np.int64)],
                (np.r_[owner, np.arange(n)], np.r_[slots, k + np.arange(n)]),
            ),
            shape=(n, k + n),
        )
        a, b = min_weight_full_bipartite_matching(mat, maximize=True)
        assert np.array_equal(a, np.arange(n))
        return int(freq[b < k].sum()), b

    best, base = optimum(weights)
    if label == "q":
        assert best == {"zl": 2569, "agreement": 2137}[name]
    print(name, label, "clean", sum(cnt.values()), "eligible", freq.sum(), "best", best, flush=True)
    for width in (1, 5):
        group = []
        for start in range(N):
            inside = (unit - start) % N < width
            forced = np.bincount(owner[~inside], minlength=n) == 0
            must = int(freq[forced].sum())
            vals = []
            for sign in (-1, 1):
                total, b = optimum(weights * (scale + sign * inside.astype(np.int64)))
                assert total == best
                vals.append(int(freq[(b < k) & (((b // 17 - start) % N) < width)].sum()))
            # Edges outside are the only positive rewards. A zero-reward
            # real assignment can be dropped, like a dummy assignment.
            _, a = optimum(weights * (~inside))
            left = int(freq[(a < k) & (((a // 17 - start) % N) >= width)].sum())
            assert best - left <= vals[0] <= vals[1] <= best
            assert must - (int(freq.sum()) - best) <= vals[0]
            key = dict(
                sample=name,
                subset=label,
                width=width,
                start=start,
                at19=(start + 18) % N + 1,
                at32=(start + 31) % N + 1,
                sites=sum(cnt.values()),
                eligible=int(freq.sum()),
                forced=must,
                best=best,
                minimum=vals[0],
                maximum=vals[1],
                without=left,
            )
            group.append(key)
            yield key
        for target in ("forced", "minimum"):
            peak = max(r[target] for r in group)
            print(width, target, peak, [r["start"] for r in group if r[target] == peak][:10])
        print("selected", group[59] if width == 5 else group[62], flush=True)


def run(out, subset):
    data = []
    for name, label, cnt in samples(corpus("zl"), corpus("it")):
        if label == subset:
            data.extend(examine(name, label, cnt))
    save(out / ("bands_" + subset + ".tsv"), data)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out", type=Path, default=ROOT)
    p.add_argument("--subset", choices=("q", "other"), required=True)
    args = p.parse_args()
    run(args.out, args.subset)
