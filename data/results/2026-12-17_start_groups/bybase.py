"""Transfer the selected two-word reset to entirely unseen bases."""

from collections import defaultdict, Counter
from itertools import product
import numpy as np
from held import ROOT, Path, read, save, features, shuffle, group, argparse


def run(out):
    rows = [r for r in read(out, "masks.tsv") if r["scope"] == "line"]
    signs = sorted({r["sign"] for r in rows})
    x = features(rows, "bound32_2")
    cells = group(rows, False)
    y = np.array([signs.index(r["sign"]) for r in rows])
    labels, live = shuffle(y, cells)
    pairs = []
    for g in cells:
        for i, j in product(g, g):
            if rows[i]["sign"] != "t" or rows[j]["sign"] != "y":
                continue
            pairs.append(
                dict(
                    base=rows[i]["base"],
                    t=rows[i]["site"],
                    y=rows[j]["site"],
                    second_t=rows[i]["second"],
                    second_y=rows[j]["second"],
                    page=int(rows[i]["page"] == rows[j]["page"]),
                    **{f"{name}{p}": int(x[idx, p - 1]) for name, idx in (("t", i), ("y", j)) for p in (61, 68, 65)},
                    gain=int(x[i, 60] + x[j, 67] - x[i, 67] - x[j, 60]),
                )
            )
    save(out / "matched.tsv", pairs)
    for page in (False, True):
        data = [r for r in pairs if r["page"] or not page]
        print("page required", page, "pairs", len(data), "gains", sorted(Counter(r["gain"] for r in data).items()))
    centered = x.copy()
    for g in cells:
        centered[g] -= x[g].mean(axis=0)
    bybase = defaultdict(list)
    for i, r in enumerate(rows):
        bybase[r["base"]].append(i)
    hot = np.ascontiguousarray(np.eye(len(signs))[labels].transpose(0, 2, 1))
    total = hot.reshape(-1, len(rows)) @ centered
    votes = np.zeros(len(labels))
    output = []
    for k, (base, g) in enumerate(bybase.items()):
        site = np.ascontiguousarray(hot[:, :, g]).reshape(-1, len(g))
        scores = total - site @ centered[g]
        winner = scores >= scores.max(axis=1, keepdims=True) - 1e-10
        local = (((site @ x[g]) * winner).sum(axis=1) / winner.sum(axis=1)).reshape(len(labels), -1).sum(axis=1)
        if k % 11 == 0:
            s = np.zeros((len(signs), 68))
            for cell in cells:
                if rows[cell[0]]["base"] == base:
                    continue
                freq = np.bincount(y[cell], minlength=len(signs)) / len(cell)
                for pos in cell:
                    s[y[pos]] += x[pos]
                    s -= freq[:, None] * x[pos]
            assert np.allclose(scores[: len(signs)], s)
            assert np.array_equal(winner[: len(signs)], s >= s.max(axis=1, keepdims=True) - 1e-10)
        votes += local
        output.append(
            dict(
                base=base,
                n=len(g),
                readable=int((x[g].sum(axis=1) > 0).sum()),
                observed=round(float(local[0]), 6),
                deals=round(float(local[1:].mean()), 6),
                gain=round(float(local[0] - local[1:].mean()), 6),
            )
        )
    save(out / "bases.tsv", sorted(output, key=lambda r: -r["gain"]))
    n = int(np.sum(x.sum(axis=1) > 0))
    print(
        "bases",
        len(bybase),
        "readable",
        n,
        "score",
        round(votes[0] / n, 6),
        "mean",
        round(votes[1:].mean() / n, 6),
        "p",
        np.mean(votes >= votes[0] - 1e-9),
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=ROOT)
    run(parser.parse_args().out)
