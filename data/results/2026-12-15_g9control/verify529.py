"""Forward check of every distinct observed q window and audit of permutation ranks."""

import csv
import json
from collections import defaultdict, Counter
from pathlib import Path
import sys
from order import wheel
from words import NAMES


def table(path):
    with path.open() as f:
        return list(csv.DictReader(f, delimiter="\t"))


def forward(root):
    # State membership is unrestricted reachability, even if the mask is empty.
    # Mask bits are absolute landing positions after the last emission.
    starts = []
    by_state = defaultdict(list)
    for line in (root / "edges").read_text().splitlines()[1:]:
        s, t, d, z = line.split()
        if z.startswith("q"):
            starts.append((int(t), z))
        by_state[int(s), z[0]].append((int(t), int(d), z))
    full = (1 << 68) - 1
    dest = [sum(1 << j for j in range(68) if (j - d) % 68 // 17 == (j // 17 - 1) % 4) for d in range(68)]

    def check(w):
        at = [defaultdict(int) for _ in range(8)]
        for t, z in starts:
            if z.startswith(w) or w.startswith(z):
                at[min(7, len(z))][t] = full
        for i in range(1, 7):
            suffix = w[i:]
            for s, pos in at[i].items():
                for t, d, z in by_state[s, w[i]]:
                    if z.startswith(suffix) or suffix.startswith(z):
                        at[min(7, i + len(z))][t] |= ((pos << d) | (pos >> (68 - d))) & dest[d]
        return int(bool(at[7])), int(any(at[7].values()))

    return check


def scores(r):
    def ratio(a, b, m=100):
        return m * int(r[a]) / int(r[b])

    return dict(
        envelope=ratio("covered", "tokens"),
        oee=ratio("oee", "chars", 1000),
        plus1=ratio("plus1", "steps"),
        mi=float(r["mi"]),
        matches=int(r["matches"]),
        cycle_rate=ratio("cycle", "q"),
    )


def main(root):
    obs = table(root / "observed.tsv")
    null = table(root / "nulls.tsv")
    summary = table(root / "summary.tsv")
    marks = table(root / "marks.tsv")
    assert (len(obs), len(null), len(summary)) == (34, 34 * 39, 34 * 6)
    backward = wheel(root)
    check = forward(root)
    checked = {}
    for name in NAMES:
        pages = json.loads((root / (name + ".json")).read_text())
        for panel in ("all", "odd"):

            def selected(rows):
                return [r for r in rows if (r["name"], r["panel"]) == (name, panel)]

            (r,) = selected(obs)
            windows = Counter()
            for page in pages[int(panel == "odd") :: (2 if panel == "odd" else 1)]:
                for ln in page["lines"]:
                    text = "".join(
                        w + ("|" if j in ln["break_after"] else "") for j, w in enumerate(ln["words"])
                    )
                    windows.update(
                        text[i : i + 7]
                        for i in range(len(text) - 6)
                        if text[i] == "q" and "|" not in text[i : i + 7]
                    )
            for w in windows.keys() - checked.keys():
                checked[w] = check(w)
                assert backward(w) == (1, *checked[w]), w
            assert sum(windows.values()) == int(r["q"])
            for j, k in enumerate(("base", "cycle")):
                assert sum(n * checked[w][j] for w, n in windows.items()) == int(r[k])
            fits = [float(g["fit"]) for g in selected(marks) if g["fit"] != "-"]
            assert (len(fits), sum(v >= 0.5 for v in fits)) == (int(r["judged"]), int(r["matches"]))
            sh = selected(null)
            assert sorted(int(x["rep"]) for x in sh) == list(range(1, 40))
            for z in selected(summary):
                k = z["test"]
                v = scores(r)[k]
                dist = sorted(scores(x)[k] for x in sh)
                rank = 1 + sum(x >= v for x in dist)
                assert float(z["value"]) == v and float(z["null_median"]) == dist[19]
                assert float(z["p"]) == rank / 40 and int(z["passed"]) == (v > dist[-2])
    print("Forward and backward paths agree on", len(checked), "distinct observed q windows")
    print("All 34 panels verified including mark counts and 204 permutation ranks")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
