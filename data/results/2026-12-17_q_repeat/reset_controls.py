"""Keep input lengths fixed and move the q boundary and the e-run annotation."""

from collections import defaultdict
from itertools import product, groupby
from statistics import median
import numpy as np
from reset_units import ROOT, OLD, Path, LETTERS, read, save, fold, sources, argparse, supply, match, common, L
from reset_pairs import corpus, UNIT

MODES = tuple(product(("qo", "yq"), ("left", "center", "right")))


def tokenize(seq, join, side, partial):
    # Boundaries between resets are hard. A length tag without an
    # eligible neighbour stays on the e. Unknown tails never score.
    raw = []
    i = 0
    while i < len(seq):
        if partial and i == len(seq) - 1 and seq[i] == join[0]:
            break
        if seq[i : i + 2] == tuple(join):
            raw.append(join.upper())
            i += 2
        else:
            raw.append(seq[i])
            i += 1
    units = []
    for c, group in groupby(raw):
        n = len(list(group))
        if c == "e":
            units.append([c, n])
        else:
            units.extend([[c, 0] for _ in range(n)])
    stop = len(units)
    if partial:
        if units and units[-1][0] == "e":
            stop -= 1
        if side == "left":
            stop -= 1
    labels = [x for x, n in units]
    for j, (c, n) in enumerate(units):
        if n > 1:
            target = j + dict(left=-1, center=0, right=1)[side]
            if not 0 <= target < len(units):
                target = j
            labels[target] += ("+" if target < j else "-" if target > j else "=") + str(n)
    return tuple(labels[: max(0, stop)])


def contexts(out):
    base = read(out, "paired_sites.tsv")
    wanted = {(r["locus"], int(r["start"]), int(r["stop"])) for r in base}
    assert len(wanted) == 159
    zl = corpus("zl")
    it = corpus("it")
    for loc, start, stop in sorted(wanted):
        tail = []
        for i, t in enumerate(zl[loc]):
            u = UNIT.findall(t["word"])
            if len(tail) >= stop:
                if i >= len(it[loc]):
                    break
                other = it[loc][i]
                if not (t["space"] and other["space"] and t["clean"] and other["clean"] and t["word"] == other["word"]):
                    break
            tail.extend(u)
        assert tail[start - 1] == "q" and tail[stop - 7] == "q"
        a = tuple(tail[start : stop - 6])
        b = tuple(tail[stop - 6 :])
        assert a[-2:] == ("y", "q") and a[0] == b[0] == "o"
        readings = {}
        for join, side in MODES:
            cut = int(join == "qo")
            g = tokenize(a[cut:] + b[:cut], join, side, False)
            nexts = tokenize(b[cut:], join, side, True)
            if len(nexts) < L:
                break
            readings[join, side] = (g, common(g[:L], nexts[:L]))
        else:
            assert len({len(v[0]) for v in readings.values()}) == 1
            yield loc, start, stop, readings


def models(out):
    observed = defaultdict(dict)
    ledger = []
    seen = set()
    original = {
        (r["locus"], int(r["start"])): (tuple(r["gap"].split()), int(r["lcp"]))
        for r in read(out, "paired_sites.tsv")
        if r["anchor"] == "qo" and r["rule"] == "length"
    }
    for loc, start, stop, readings in contexts(out):
        g, k = readings["qo", "center"]
        expected, j = original[loc, start]
        assert tuple(u.replace("QO", "Q").replace("e=", "E") for u in g) == expected and j == k
        for (join, side), (g, k) in readings.items():
            ledger.append(
                dict(
                    locus=loc,
                    start=start,
                    stop=stop,
                    first=int(loc not in seen),
                    join=join,
                    side=side,
                    gap=" ".join(g),
                    lcp=k,
                )
            )
            for subset in (("all", "line") if loc not in seen else ("all",)):
                obs = observed[subset, join, side]
                obs.setdefault(g, np.zeros(L + 1, dtype=np.int64))[k] += 1
        seen.add(loc)
    assert len(observed) == 12 and all(len(data) == 6 for data in observed.values())
    save(out / "control_sites.tsv", ledger)
    return observed


def run(out):
    data = models(out)
    results = []
    for row in read(OLD, "ranges.tsv"):
        if row["sample"] != "zl":
            continue
        name = row["book"]
        lang = name.split("_")[0]
        seq = np.array(fold(next(b for b in sources.corpora.texts(lang) if b.name == name), lang))
        raw = "".join(LETTERS[j] for j in seq)
        cache = {d: supply(seq, d) for d in {len(g) for obs in data.values() for g in obs}}
        for (subset, join, side), obs in data.items():
            matched = match(cache, raw, obs)
            n = sum(int(v.sum()) for v in obs.values())
            results.append(
                dict(
                    book=name,
                    subset=subset,
                    join=join,
                    side=side,
                    sites=n,
                    missed=n - sum(v for w, v in matched.values()),
                )
            )
    save(out / "controls.tsv", results)
    for subset, join, side in sorted(data):
        ref = {
            r["book"]: r["missed"]
            for r in results
            if r["subset"] == subset and r["join"] == "qo" and r["side"] == "center"
        }
        rows = [r for r in results if (r["subset"], r["join"], r["side"]) == (subset, join, side)]
        delta = [r["missed"] - ref[r["book"]] for r in rows]
        print(
            subset,
            join,
            side,
            rows[0]["sites"],
            "min",
            min(r["missed"] for r in rows),
            "change",
            median(delta),
            "better/tied/worse",
            sum(n < 0 for n in delta),
            delta.count(0),
            sum(n > 0 for n in delta),
        )


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out", type=Path, default=ROOT)
    run(p.parse_args().out)
