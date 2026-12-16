"""One I545 calibration and a separate frozen manuscript and control run."""
import csv
import sys
from pathlib import Path

import conditional
import numpy as np
from box import sources
from choice import FEATURES, FORMS, draw, extract, fit, layout, source, write


def verify(sites, y, panels, scores, records):
    """Check all four observed rank statistics against direct pair comparisons."""
    if scores is None:
        return
    acc = []
    for g in panels[1]:
        pairs = [scores[a]-scores[b] for a in g for b in g if y[a] and not y[b]]
        d = np.array(pairs)
        acc.append(((d > 1e-10) + 0.5*(abs(d) <= 1e-10)).mean(axis=0))
    assert np.allclose(np.mean(acc, axis=0), [records[0]["baseline"], *(r["accuracy"] for r in records)])
    assert all(sites[g[0]]["panel"] == 1 for g in panels[1])


def plant(root, sites, y, panels):
    results = []
    for strong in (True, False):
        count = 0
        for seed in range(54500, 54532):
            sim = draw(sites, y, panels, seed, strong)
            for cells in panels:
                for g in cells:
                    assert sum(sim[g]) == sum(y[g])
            records, scores = fit(sites, sim, panels, ("ending" if strong else "coin")+str(seed))
            verify(sites, sim, panels, scores, records)
            results.extend(records)
            count += records[0]["hit"] if strong else max(r["hit"] for r in records)
        print("planted ending" if strong else "coin", count, "of 32")
    write(root/"calibration.tsv", results)


def predictions(root, sites, y, cells, scores, records):
    best = int(np.argmax([round(r["gain"], 10) for r in records]))
    examples = []
    for g in cells:
        order = sorted(g, key=lambda i: -round(scores[i, best+1], 10))
        take = set(order[:sum(y[g])])
        for i in g:
            site = sites[i]
            guess = FORMS[site["form"]] if i in take else site["form"]
            examples.append(dict(order=i, feature=FEATURES[best], prediction=guess,
                                 correct=int(guess == site["actual"]), score=scores[i, best+1], **site))
    examples.sort(key=lambda r: r["order"])
    write(root/"choices.tsv", examples)
    for r in examples[:10]:
        print(r["page"], r["line"], r["before"], r["prediction"], r["actual"], r["correct"])


def report(root, rows, sites, y, panels):
    with (root/"calibration.tsv").open() as stream:
        assert len(list(csv.DictReader(stream, delimiter="\t"))) == 192
    results, scores = fit(sites, y, panels, "real")
    verify(sites, y, panels, scores, results)
    print(*results, sep="\n")
    predictions(root, sites, y, panels[1], scores, results)
    indices = {r["page"]: r["odd"] for r in rows}

    def append(label, data, field="real"):
        slots, _ = extract(data, field)
        labels, groups = layout(slots)
        records, ranks = fit(slots, labels, groups, label)
        verify(slots, labels, groups, ranks, records)
        results.extend(records)
        print(label, "eligible", len(slots), "mixed", records[0]["slots0"], records[0]["slots1"],
              "enough", records[0]["enough"], "hits", sum(r["hit"] for r in records))

    for field in rows[0]:
        if field.startswith(("b0_", "b5_")):
            append(field, rows, field)
    for label in ("zl", "it"):
        append(label, conditional.transcribed(sources.pages(label, language="B"), indices))
    write(root/"scores.tsv", results)


if __name__ == "__main__":
    root = Path(sys.argv[1])
    root.mkdir(exist_ok=True, parents=True)
    rows = source()
    sites, counts = extract(rows)
    assert [counts[f, p] for f in ("cheky", "checkhy", "sheky", "sheckhy") for p in (0, 1)] == [
        23, 19, 19, 26, 16, 9, 16, 17]
    y, panels = layout(sites)
    if sys.argv[2] == "plant":
        plant(root, sites, y, panels)
    else:
        assert sys.argv[2] == "panel"
        report(root, rows, sites, y, panels)
