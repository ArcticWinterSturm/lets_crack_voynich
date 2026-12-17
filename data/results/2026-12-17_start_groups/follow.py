"""Audit the two selected comparisons using fixed out-of-fold predictions."""

from collections import defaultdict
import numpy as np
from held import ROOT, Path, read, save, features, shuffle, group, fit, argparse
from starts import sources, sites, links, reverse, direct, unitize, steps, norm, contact_index


def extra(rows):
    used = {r["site"] for r in rows}
    lines = {line[0].locus: line for line in sources.lines("zl", kind="P")}
    out = []
    wanted = set()
    pieces = []
    for r in sites():
        if r.scope != "line" or r.page in ("f57v", "f66r") or r.location in used:
            continue
        line = lines[r.location.rsplit(".", 1)[0]]
        if len(line) < 2 or any(t.uncertain or "?" in t.written for t in line[:2]) or line[1].before != " ":
            continue
        assert len(line) == 2 or line[2].uncertain or "?" in line[2].written or line[2].before != " "
        a, b = unitize(r.base), unitize(line[1].written)
        x = norm(a + b)
        wanted.update(x[i:j] for i in range(len(x)) for j in range(i + 2, len(x) + 1))
        pieces.append((a, b))
        out.append(
            dict(
                site=r.location,
                page=r.page,
                hand=r.hand,
                language=r.language,
                base=r.base,
                sign=r.sign,
                fold=0 if r.page == "fRos" else int(r.page[1:].split("r")[0].split("v")[0]) % 5,
                second=line[1].written,
            )
        )
    index = contact_index(wanted)
    lengths = sorted(set(map(len, index)))
    for r, (a, b) in zip(out, pieces):
        options = links(a + b, [len(a)], index, lengths)
        r["bound32_2"] = reverse(options, steps(31, 0)[1])
        assert r["bound32_2"] == direct(options, 31)
    return out


def train(x, y, folds, cells, k, reset):
    if not reset:
        x = x / np.maximum(1, x.sum(axis=1, keepdims=True))
    models = []
    for f in range(5):
        scores = np.zeros((k, 68))
        for g in cells:
            subset = [i for i in g if folds[i] != f]
            if len(subset) > 1:
                scores += np.eye(k)[y[subset]].T @ (x[subset] - x[subset].mean(axis=0))
        axis = 1 if reset else 0
        win = scores >= scores.max(axis=axis, keepdims=True) - 1e-10
        models.append(win / win.sum(axis=axis, keepdims=True))
    return models


def assess(rows, key, models, signs, mode, detail, reset):
    x = features(rows, key)
    if not reset:
        x /= np.maximum(1, x.sum(axis=1, keepdims=True))
    scores = np.array([models[int(r["fold"])] @ x[i] for i, r in enumerate(rows)])
    y = np.array([signs.index(r["sign"]) for r in rows])
    cells = group(rows, mode == "page")
    if mode == "fold":
        cells = [[i for i in g if int(rows[i]["fold"]) == f] for g in cells for f in range(5)]
        cells = [g for g in cells if g]
    n = int(np.sum(x.sum(axis=1) > 0))
    labels, live = shuffle(y, cells)
    vals = scores[np.arange(len(y)), labels].sum(axis=1) / n
    bypage = defaultdict(float)
    bysign = defaultdict(float)
    for g in cells:
        for i in g:
            actual = scores[i, y[i]]
            expected = scores[i, y[g]].mean()
            d = actual - expected
            bypage[rows[i]["page"]] += d
            bysign[rows[i]["sign"]] += d
            detail.append(
                dict(
                    test=mode,
                    site=rows[i]["site"],
                    sign=rows[i]["sign"],
                    base=rows[i]["base"],
                    page=rows[i]["page"],
                    mask=int(rows[i][key]),
                    observed=round(actual, 9),
                    expected=round(expected, 9),
                    excess=round(d, 9),
                )
            )
    top = max(bypage, key=bypage.get)
    print(
        mode,
        "rows",
        len(rows),
        "readable",
        n,
        "movable",
        live,
        "score",
        round(vals[0], 6),
        "deal",
        round(vals[1:].mean(), 6),
    )
    if mode == "additional":
        print("additional conditional p", float(np.mean(vals >= vals[0] - 1e-10)))
    else:
        expected = 0.7470356 if reset else 0.242686
        assert abs(vals[0] - expected) < 1e-6
    print(
        "excess",
        round(sum(bypage.values()), 4),
        "leading page",
        top,
        round(bypage[top], 4),
        "positive pages",
        sum(v > 1e-8 for v in bypage.values()),
        "negative",
        sum(v < -1e-8 for v in bypage.values()),
        "by sign",
        {s: round(v, 3) for s, v in sorted(bysign.items())},
    )


def run(out):
    rows = [r for r in read(out, "masks.tsv") if r["scope"] == "line"]
    signs = sorted({r["sign"] for r in rows})
    k = len(signs)
    y = np.array([signs.index(r["sign"]) for r in rows])
    folds = np.array([int(r["fold"]) for r in rows])
    cells = group(rows, False)
    for strict in (False, True):
        labels, _ = shuffle(y, group(rows, strict))
        onehot = np.ascontiguousarray(np.eye(k)[labels].transpose(0, 2, 1))
        panel = []
        for n in (2, 3):
            block = []
            for key in ("joined19", "joined32", "bound19", "bound32"):
                for reset in (False, True):
                    scores = fit(features(rows, key + "_" + str(n)), onehot, folds, cells, reset)
                    z = (scores - scores.mean()) / scores.std()
                    block.append(z)
            v = np.max(block, axis=0)
            print("page", strict, "words", n, "max p", np.mean(v >= v[0] - 1e-9))
            panel.extend(block)
        v = np.max(panel, axis=0)
        print("page", strict, "both max p", np.mean(v >= v[0] - 1e-9))
    models = train(features(rows, "bound32_2"), y, folds, cells, k, True)
    save(
        out / "settings.tsv",
        [
            dict(fold=f, **{c: " ".join(str(a + 1) for a in np.flatnonzero(m[i])) for i, c in enumerate(signs)})
            for f, m in enumerate(models)
        ],
    )
    detail = []
    assess(rows, "bound32_2", models, signs, "fold", detail, True)
    other = extra(rows)
    save(out / "extra.tsv", other)
    assess(other, "bound32_2", models, signs, "additional", detail, True)
    models = train(features(rows, "joined19_3"), y, folds, cells, k, False)
    assess(rows, "joined19_3", models, signs, "page", detail, False)
    save(out / "contributions.tsv", detail)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=ROOT)
    run(parser.parse_args().out)
