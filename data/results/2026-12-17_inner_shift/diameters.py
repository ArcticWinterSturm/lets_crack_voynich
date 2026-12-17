"""Reselect keys, homes and orientations after shuffling paired contacts."""

import random
from functools import lru_cache
import numpy as np
from inner_shift import ROOT, OLD, options, unique, assignments, inventory, read, save, segment, argparse, Path
from inner_scores import weights

IDENTITY = tuple(range(17))
DRAWS = 999


def rings(h, r):
    return [frozenset(w for w, hits in cell.items() if any(r == item[1] for item in hits)) for cell in options(h, 0, 1)]


THIRD = [rings(h, 3) for h in (18, 31)]
FOURTH = [rings(h, 4) for h in (18, 31)]
PAIRS = [[[(tuple(sorted(a | b))) for b in FOURTH[t]] for a in THIRD[s]] for s in (0, 1) for t in (0, 1)]


def rows(perm, sign, d, s):
    entries = PAIRS[2 * s + (s + d) % 2]
    return [entries[i][perm[(sign * i + d) % 17]] for i in IDENTITY]


@lru_cache(None)
def paths(pool):
    names, values = panel
    full = []
    use = []
    for i, name in enumerate(names):
        try:
            pieces = segment(pool + ("qo",), name)
        except ValueError:
            continue
        assert pieces[-1] == "qo"
        full.append([pool.index(w) for w in pieces[:-1]])
        use.append(i)
    return (
        np.array([j for path in full for j in path], dtype=np.int32),
        np.repeat(np.arange(len(use)), [len(p) for p in full]),
        np.array([0] + [len(p) for p in full]).cumsum()[:-1],
        np.array([j + 1 for p in full for j in range(len(p))]),
        values[use, :2],
    )


def vectors(key, s):
    pool = tuple(sorted(key))
    ids, owner, start, n, v = paths(pool)
    ix = np.array([key.index(w) for w in pool])
    c = np.r_[0, ix[ids].cumsum()]
    sums = c[1:] - c[start[owner]]
    # Each zero prefix rules out that home for this interval.
    bad = np.zeros((17, len(v)), dtype=bool)
    home = np.arange(s, 34, 2)
    a, b = np.nonzero((sums[None, :] - home[:, None] * n[None, :]) % 17 == 0)
    bad[a, owner[b]] = True
    return ~bad, v


@lru_cache(None)
def choose(key, s):
    good, v = vectors(key, s)
    scores = good.astype(np.int32) @ v
    i = int(scores[:, 0].argmax())
    train, held = scores[i].tolist()
    return (-train, key, 2 * i + s + 1, held)


def find(perm):
    result = []
    for sign in (1, -1):
        for d in range(34):
            group = []
            for s in (0, 1):
                cells = rows(perm, sign, d, s)
                if perm == IDENTITY:
                    assert cells == inventory(options((18, 31)[s], d, sign))
                if len(set().union(*cells)) < 17:
                    continue
                for key in assignments(cells):
                    if unique(tuple(sorted(key))):
                        group.append(choose(key, s) + (int(sign < 0), d))
            result.append((len(group), min(group) if group else None))
    return result


def summarize(idx, items, mode):
    available = [w for count, w in items if count]
    best = min(available) if available else (0, (), 0, 0, 0, -1)
    train, key, home, held, flip, d = best
    return dict(
        draw=idx,
        mode=mode,
        usable=len(available),
        maximum=max(c for c, _ in items),
        total=sum(c for c, _ in items),
        train=-train,
        held=held,
        home=home,
        sign=1 - 2 * flip,
        shift=d,
        units=" ".join(key) or "-",
    )


def run(out):
    global panel
    panel = weights(OLD)
    rng = random.Random(569)
    result = []
    for i in range(DRAWS + 1):
        groups = find(tuple(rng.sample(IDENTITY, 17)) if i else IDENTITY)
        for mode, limit in (("fixed", 1), ("forward", 34), ("both", 68)):
            result.append(summarize(i, groups[:limit], mode))
    save(out / "diameters.tsv", result)
    for mode in ("fixed", "forward", "both"):
        ref, *null = [r for r in result if r["mode"] == mode]
        print(mode, ref)
        print("usable", sum(bool(r["usable"]) for r in null))
        for k in ("usable", "maximum", "total", "train", "held"):
            print(k, "at least reference", sum(r[k] >= ref[k] for r in null), "max", max(r[k] for r in null))
    print("different scored keys", choose.cache_info().currsize, "unit sets", paths.cache_info().currsize)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out", type=Path, default=ROOT)
    run(p.parse_args().out)
