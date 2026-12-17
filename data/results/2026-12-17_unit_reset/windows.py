"""Branch and bound over contiguous excerpts. Store a complete interval certificate."""

from collections import defaultdict
from functools import lru_cache
import numpy as np
from nested import ROOT, Path, after_q, profile, collapse, build, best, samples, fold, sources, save, read, argparse

NAMES = ("zl", "agreement_collapsed")
CHUNK = 32768
TOLERANCE = 25


def inputs(out):
    seqs = samples()
    size = sum(map(len, seqs["zl"]))
    groups = [seqs["zl"], [tuple(map(collapse, g)) for g in seqs["agreement"]]]
    counts = [after_q(group)[5] for group in groups]
    targets = [profile(c) for c in counts]
    totals = [c.total() for c in counts]
    figures = read(out, "nested.tsv")
    sources_by_name = {r["book"]: r["language"] for r in figures}
    return size, targets, totals, figures, sources_by_name


def one(text, name, size, targets, totals, figures, limit):
    @lru_cache(None)
    def missed(a, b):
        values = best(build(text[a : b + size], 6), targets)
        return tuple(t - s for t, s in zip(totals, values))

    end = len(text) - size
    upper = [(v, 0) for v in missed(0, 0)]
    for k, target in enumerate(NAMES):
        ref = next(r for r in figures if r["sample"] == target and r["mode"] == "equal" and r["book"] == name)
        assert upper[k][0] == int(ref["missed"])

    def add(a, b):
        windows[a] = (b, missed(a, b))
        for k, v in enumerate(missed(a, a)):
            upper[k] = min(upper[k], (v, a))

    windows = {}
    for i in range(0, end + 1, CHUNK):
        add(i, min(i + CHUNK - 1, end))
    while True:
        gap, a = max((max(u[0] - x for u, x in zip(upper, lower)), a) for a, (b, lower) in windows.items())
        if gap <= TOLERANCE or missed.cache_info().misses >= limit:
            break
        b, lower = windows.pop(a)
        assert a < b
        mid = (a + b) // 2
        add(a, mid)
        add(mid + 1, b)
        assert all(windows[start][1][k] >= lower[k] for k in range(len(NAMES)) for start in (a, mid + 1))
    records = []
    for a, (b, lower) in sorted(windows.items()):
        for k, target in enumerate(NAMES):
            records.append(
                dict(
                    book=name,
                    n=len(text),
                    sample=target,
                    start=a + 1,
                    stop=b + 1,
                    lower=lower[k],
                    at_start=missed(a, a)[k],
                )
            )
    print(
        name,
        "evaluations",
        missed.cache_info().misses,
        "limits",
        [(min(row["lower"] for row in records if row["sample"] == n), v[0]) for n, v in zip(NAMES, upper)],
        flush=True,
    )
    return records


def run(out, shard, parts, limit):
    size, targets, totals, figures, by_name = inputs(out)
    results = []
    for name in sorted(by_name)[shard::parts]:
        lang = by_name[name]
        text = np.array(fold(next(b for b in sources.corpora.texts(lang) if b.name == name), lang))
        results.extend(one(text, name, size, targets, totals, figures, limit))
    save(out / f"windows{shard}.tsv", results)


def gather(out, parts):
    rows = [row for i in range(parts) for row in read(out, f"windows{i}.tsv")]
    groups = defaultdict(list)
    for row in rows:
        groups[row["sample"], row["book"]].append(row)
    summary = []
    for (sample, book), data in sorted(groups.items()):
        pos = 1
        for row in data:
            assert int(row["start"]) == pos and int(row["lower"]) <= int(row["at_start"])
            pos = int(row["stop"]) + 1
        assert pos == int(data[0]["n"]) - 131500 + 2
        low = min(int(r["lower"]) for r in data)
        high, start = min((int(r["at_start"]), int(r["start"])) for r in data)
        summary.append(
            dict(
                sample=sample,
                book=book,
                windows=len(data),
                starts=pos - 1,
                lower=low,
                upper=high,
                witness=start,
                gap=high - low,
            )
        )
    assert len(summary) == 42
    for target in NAMES:
        sub = [r for r in summary if r["sample"] == target]
        print(
            target,
            "starts",
            sum(r["starts"] for r in sub),
            "largest gap",
            max(r["gap"] for r in sub),
            "lower",
            min(r["lower"] for r in sub),
            "best",
            min((r["upper"], r["book"], r["witness"]) for r in sub),
        )
    save(out / "ranges.tsv", summary)
    save(out / "windows.tsv", sorted(rows, key=lambda r: (r["book"], int(r["start"]), r["sample"])))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=ROOT)
    parser.add_argument("--parts", type=int, default=21)
    parser.add_argument("--shard", type=int)
    parser.add_argument("--limit", type=int, default=250)
    args = parser.parse_args()
    if args.shard is None:
        gather(args.out, args.parts)
    else:
        run(args.out, args.shard, args.parts, args.limit)
