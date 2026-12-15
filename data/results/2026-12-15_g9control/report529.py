"""Combine measurements without selecting settings or seeds."""

import csv
from pathlib import Path
from statistics import median
import sys
from words import BENCH, NAMES, NNULL, save

KEYS = ("envelope", "oee", "plus1", "mi", "matches", "cycle_rate")
LABELS = (
    "Envelope coverage (%)",
    "oee per 1,000 characters",
    "Step +1 (%)",
    "Seam MI (bits)",
    "Matching mark groups",
    "1234 coverage (%)",
)
DIGITS = (2, 3, 2, 4, 1, 2)


def read(path):
    with path.open() as f:
        return list(csv.DictReader(f, delimiter="\t"))


def combine(root, name):
    word = read(root / (name + ".words"))
    orders = read(root / (name + ".order"))
    assert len(orders) == len(word) == 2 * (NNULL + 1)
    for r in orders:
        selected = [z for z in word if z["rep"] == r["rep"] and (r["panel"] == "all" or z["odd"] == "1")]
        assert len(selected) == (2 if r["panel"] == "all" else 1)
        for k in ("tokens", "chars", "covered", "oee", "bench_words", *BENCH):
            r[k] = sum(int(z[k]) for z in selected)
        yield r


def values(r):
    return [
        100 * r["covered"] / r["tokens"],
        1000 * r["oee"] / r["chars"],
        100 * int(r["plus1"]) / int(r["steps"]),
        float(r["mi"]),
        int(r["matches"]),
        100 * int(r["cycle"]) / int(r["q"]),
    ]


def per_stream(obs, rows):
    ref = values(obs)
    assert len(rows) == NNULL
    for i, k in enumerate(KEYS):
        vals = [values(r)[i] for r in rows]
        h = sum(v >= ref[i] for v in vals)
        yield dict(
            panel=obs["panel"],
            name=obs["name"],
            test=k,
            value=ref[i],
            null_min=min(vals),
            null_median=median(vals),
            null_max=max(vals),
            gap=ref[i] - median(vals),
            p=(1 + h) / (1 + len(vals)),
            passed=int(h <= 1),
        )


def span(v, n):
    return f"{median(v):.{n}f} [{min(v):.{n}f}, {max(v):.{n}f}]"


def summary(data, fp):
    for panel in ("all", "odd"):
        print("##", ("All B pages" if panel == "all" else "Held-out layout pages"), file=fp)
        print("\n| Test | Manuscript | G9 base (β 0) | G9 extra seam (β 0.5) | Manuscript shuffle |", file=fp)
        print("|---|---:|---:|---:|---:|", file=fp)
        for key, label, n in zip(KEYS, LABELS, DIGITS):
            z = [row for row in data if row["panel"] == panel and row["test"] == key]
            obs = z[0]
            assert obs["name"] == "real" and len(z) == 17
            cells = [label, format(obs["value"], f".{n}f") + (" pass" if obs["passed"] else " fail")]
            for j in ("b0_", "b5_"):
                subset = [r for r in z if r["name"].startswith(j)]
                assert len(subset) == 8
                count = sum(r["passed"] for r in subset)
                cells.append(span([r["value"] for r in subset], n) + f" {count}/8")
            cells.append(f"{obs['null_median']:.{n}f} [{obs['null_min']:.{n}f}, {obs['null_max']:.{n}f}]")
            print("| " + " | ".join(cells) + " |", file=fp)
        if panel == "all":
            print(file=fp)


def main(root):
    data = []
    groups = []
    scores = []
    for name in NAMES:
        rows = list(combine(root, name))
        data.extend(rows)
        groups.extend(read(root / (name + ".groups")))
        for panel in ("all", "odd"):
            sub = [r for r in rows if r["panel"] == panel]
            assert [int(r["rep"]) for r in sub] == list(range(NNULL + 1))
            scores.extend(per_stream(sub[0], sub[1:]))
    save(root / "observed.tsv", [r for r in data if r["rep"] == "0"])
    save(root / "nulls.tsv", [r for r in data if r["rep"] != "0"])
    save(root / "marks.tsv", groups)
    save(root / "summary.tsv", scores)
    summary(scores, sys.stdout)


if __name__ == "__main__":
    main(Path(sys.argv[1]))
