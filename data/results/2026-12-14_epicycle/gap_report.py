"""Compare the true marker with other cuts of exactly the same string."""

import sys
from collections import Counter
from pathlib import Path
from statistics import mean

from gap_data import choices


def outputs(work, stem):
    ws = (work / f"{stem}-words").read_text().splitlines()
    out = {}
    for line in (work / f"{stem}-results").read_text().splitlines():
        i, *x = map(int, line.split())
        assert len(x) == len(ws)
        out[i] = x
    assert len(out) == 42
    return ws, out


def compare(values):
    null = sorted(values[i] for i in range(1, 40))
    print(
        "drawn",
        values[0],
        "controls min median max",
        null[0],
        null[19],
        null[-1],
        "at least as high",
        sum(v >= values[0] - 1e-10 for v in null),
        "of",
        len(null),
        "32/12",
        values[40],
        "52/27",
        values[41],
    )


def summarize(data, scores, show=False):
    totals = Counter()
    for w in data:
        actual, following, at, subs = choices(w)
        vals = [int(scores[x] > 0) for x in at]
        hits = [vals[actual]] + [int(scores[x] > 0) for x in subs]
        if show and w == "qockhey":
            print(w, "rules", hits, "positions", vals)
        totals["types"] += 1
        for key, z in zip(["empty", "omit", "letter", "ch", "chK", "Kch"], hits):
            totals[key] += z
        totals["unique"] += int(hits[0] and sum(hits) == 1)
        totals["empty_only_vs_omit"] += int(hits[0] and not hits[1])
        totals["omit_only_vs_empty"] += int(hits[1] and not hits[0])
        for method in ("any", "matched"):
            keep = [v for j, v in enumerate(vals) if method == "any" or following[j] == following[actual]]
            if len(keep) < 2:
                continue
            totals[method + "_eligible"] += 1
            totals[method + "_observed"] += hits[0]
            totals[method + "_expected"] += mean(keep)
            totals[method + "_variable"] += int(min(keep) != max(keep))
            totals[method + "_excess"] += hits[0] - mean(keep)
    return {k: round(v, 5) for k, v in totals.items()}


def main():
    work = Path(sys.argv[1])
    other, result = outputs(work, "other")
    print("fragments without q", len(other), "length", 20)
    compare({i: sum(x) for i, x in result.items()})
    words, result = outputs(work, "gap")
    for label in [1, 0]:
        sample = [
            w for i, w, n in (s.split() for s in (work / "gap-types").read_text().splitlines()) if int(i) == label
        ]
        by = {}
        for i, v in result.items():
            by[i] = summarize(sample, dict(zip(words, v)), i in [0, 40, 41])
            if i in (0, 40, 41):
                print("source", label, "rule", i, by[i])
        if label:
            assert by[0]["empty"] == len(sample)
        for key in ["empty", "omit", "letter", "any_excess", "matched_excess"]:
            print("source", label, key, end=" ")
            compare({i: x[key] for i, x in by.items()})


if __name__ == "__main__":
    main()
