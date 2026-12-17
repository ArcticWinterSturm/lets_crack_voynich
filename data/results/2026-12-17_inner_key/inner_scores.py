"""Reselect the best key on the training folios for the real and shuffled spokes."""

from collections import Counter
import numpy as np
from inner_keys import ROOT, Path, LETTERS, START, read, save, intervals, segment, decode, encode, argparse

HOMES = tuple(range(0, 34, 2))
METRICS = ("train", "held", "all", "agreement", "types", "design", "design_sites", "other")
DRAWS = 999


def weights(out):
    data = intervals("zl")
    raw = Counter()
    for r in read(out, "panel.tsv"):
        raw[r["sample"], r["part"], r["interval"]] += int(r["sites"])
    names = []
    vals = []
    for r in data:
        t = r["interval"]
        train = raw["zl", "train", t]
        held = raw["zl", "held", t]
        both = raw["agreement", "train", t] + raw["agreement", "held", t]
        sites = train + held
        target = int(r["target"])
        assert sites == int(r["sites"])
        names.append(t)
        vals.append([train, held, sites, both, 1, target, sites * target, sites * (1 - target)])
    return names, np.array(vals, dtype=np.int32)


def one(key, names, values, perms):
    paths = []
    use = []
    for i, text in enumerate(names):
        try:
            units = segment(key + ("qo",), text)
        except ValueError:
            continue
        assert units[-1] == "qo" and "qo" not in units[:-1]
        paths.append(tuple(key.index(w) for w in units[:-1]))
        use.append(i)
    scores = np.zeros((len(HOMES), len(perms), len(METRICS)), dtype=np.int32)
    cols = values[use]
    # Pad the empty interval with a dummy step whose sum is nonzero
    # at every home. Every other position is a proper prefix.
    owners = np.array([i for i, p in enumerate(paths) for _ in range(max(1, len(p)))])
    starts = np.array([0] + list(np.cumsum([max(1, len(p)) for p in paths])))[:-1]
    widths = np.array([k + 1 for p in paths for k in range(max(1, len(p)))])
    cells = np.array([k for p in paths for k in (p or (0,))])
    empty = np.array([not p for p in paths])
    order = np.array(use)
    assert np.array_equal(owners[starts], np.arange(len(paths)))
    for a in range(0, len(perms), 100):
        batch = perms[a : a + 100]
        sums = np.cumsum(batch[:, cells], axis=1, dtype=np.int32)
        sums -= np.column_stack((np.zeros(len(batch), dtype=np.int32), sums[:, starts[1:] - 1]))[:, owners]
        reduced = sums % 17
        for j, h in enumerate(HOMES):
            valid = ~np.logical_or.reduceat(reduced == (widths * h % 17), starts, axis=1)
            valid[:, empty] = True
            scores[j, a : a + len(batch)] = valid.astype(np.float64) @ cols.astype(np.float64)
            if a == 0:
                for t, p, ok in zip(order, paths, valid[0]):
                    units = [key[k] for k in p] + ["qo"]
                    decoded = decode(h, key, START, units)
                    assert (decoded is not None) == ok
                    if ok:
                        assert encode(h, key, START, decoded) == names[t]
    return scores, cols.sum(axis=0)


def run(out):
    names, values = weights(out)
    print("available", dict(zip(METRICS, values.sum(axis=0).tolist())))
    pool = sorted((r for r in read(out, "keys.tsv") if r["collision"] == "-"), key=lambda r: r["units"].split())
    rng = np.random.default_rng(567)
    perms = np.stack([np.arange(17)] + [rng.permutation(17) for _ in range(DRAWS)])
    sets = []
    details = []
    for r in pool:
        key = tuple(r["units"].split())
        scores, ceiling = one(key, names, values, perms)
        for j, h in enumerate(HOMES):
            possible = "e" in key and decode(h, key, START, list("keedy")) is not None
            details.append(
                dict(
                    id=r["id"],
                    home=h + 1,
                    single=int(r["single"]),
                    keedy=int(possible),
                    ceiling=int(ceiling[2]),
                    **dict(zip(METRICS, scores[j, 0].tolist())),
                )
            )
            sets.append(scores[j])
    save(out / "home_scores.tsv", details)
    print("joined checks", len(details), "best", max(r["all"] for r in details))
    settings = np.stack(sets)
    summary = []
    all_scores = []
    for selection in ("original", "odd"):
        for family in ("single", "extended"):
            ids = [
                i
                for i, r in enumerate(details)
                if (selection == "odd" or r["home"] == 19) and (family == "extended" or r["single"])
            ]
            for select, test in (("train", "held"), ("all", "all")):
                c = settings[ids]
                idx = c[:, :, METRICS.index(select)].argmax(axis=0)
                picked = c[idx, np.arange(DRAWS + 1)]
                rows = [details[ids[i]] for i in idx]
                for n, row in enumerate(rows):
                    all_scores.append(
                        dict(
                            selection=selection,
                            family=family,
                            select=select,
                            trial=n,
                            id=row["id"],
                            home=row["home"],
                            **dict(zip(METRICS, picked[n].tolist())),
                        )
                    )
                score = picked[:, METRICS.index(test)]
                ge = int((score[1:] >= score[0]).sum())
                actual = rows[0]
                summary.append(
                    dict(
                        selection=selection,
                        family=family,
                        select=select,
                        metric=test,
                        id=actual["id"],
                        home=actual["home"],
                        score=int(score[0]),
                        median=float(np.median(score[1:])),
                        at_least=ge,
                        rank=(ge + 1) / (DRAWS + 1),
                    )
                )
                print(
                    selection,
                    family,
                    test,
                    actual["id"],
                    actual["home"],
                    int(score[0]),
                    "median",
                    np.median(score[1:]),
                    "at least",
                    ge,
                    "of",
                    DRAWS,
                )
    save(out / "scores.tsv", summary)
    save(out / "draws.tsv", all_scores)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out", type=Path, default=ROOT)
    run(p.parse_args().out)
