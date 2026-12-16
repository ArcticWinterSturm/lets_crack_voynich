"""Recompute the primary pair scores from archived windows and describe i runs post hoc."""
from collections import Counter, defaultdict
from pathlib import Path
import csv
import sys
import numpy as np


def read(name):
    with (Path(sys.argv[1]) / name).open() as f:
        return list(csv.DictReader(f, delimiter="\t"))


def replay(pairs, result):
    order = result["task"] == "order"
    denominator = 5 if order else 6
    pages = [defaultdict(Counter) for _ in range(2)]
    for r in pairs:
        assert r["x_mark"][1] == r["y_mark"]
        assert r["x_loc"].split(".")[1] != r["y_loc"].split(".")[1]
        total = pages[int(r["panel"])][r["page"]]
        for col, sign in (("x_right", 1), ("x_left", -1), ("y_right", -1), ("y_left", 1)):
            w = r[col].split()
            assert len(w) == 6
            if order:
                for a, b in zip(w, w[1:]):
                    total[a,b] += sign
                    total[b,a] -= sign
            else:
                for c in w:
                    total[c] += sign
    left, right = [[panel[p] for p in sorted(panel)] for panel in pages]
    crosses = np.array([[sum(row[c]*col[c] for c in row)//(1+order)
                         for col in right] for row in left])
    dot = crosses.sum()/(int(result["even"])*int(result["odd"])*denominator**2)
    assert dot == float(result["dot"])
    rng = np.random.default_rng(536200)
    sg = [rng.integers(2, size=(1999, n))*2-1 for n in crosses.shape]
    wins = sum(a @ crosses @ b >= crosses.sum() for a,b in zip(*sg))
    assert (wins+1)/2000 == float(result["p"])
    print(result["task"], "dot", dot, "at least observed", wins, "of 1999")


def windows(label, pairs):
    rows = []
    for field in ("x_left", "x_right", "y_left", "y_right"):
        signs = [r[field].split() for r in pairs]
        values = Counter(c for w in signs for c in w)
        runs = sum(c == "i" and (j == 0 or w[j-1] != "i") for w in signs for j,c in enumerate(w))
        rows.append(dict(group=label, field=field, pairs=len(pairs), total=sum(values.values()),
                         i=values["i"], i_runs=runs, o=values["o"], l=values["l"], ch=values["ch"], sh=values["sh"]))
    print(label, "pairs", len(pairs), "i", [r["i"] for r in rows], "runs", [r["i_runs"] for r in rows],
          "i per visible run", [round(r["i"]/r["i_runs"],3) if r["i_runs"] else None for r in rows],
          "o", [r["o"] for r in rows])
    return rows


pairs = [r for r in read("pairs.tsv") if r["name"] == "real"]
results = read("scores.tsv")
for r in results:
    if r["name"] == "real":
        replay(pairs,r)
print("shuffle moves", min(int(r["moved"]) for r in results if r["name"].startswith("shuffle")),
      max(int(r["moved"]) for r in results if r["name"].startswith("shuffle")))
for side in ("x_prev","y_prev"):
    print(side, sorted(Counter(r[side] for r in pairs).items()))
print("post hoc counts in x_left x_right y_left y_right order")
rows = windows("all",pairs)
for z in ("0","1"):
    rows += windows(z, [r for r in pairs if r["panel"] == z])
rows += windows("matching_previous_end_class", [r for r in pairs if r["x_prev"] == r["y_prev"]])
with (Path(sys.argv[1])/"counts.tsv").open("w") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]), delimiter="\t", lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
