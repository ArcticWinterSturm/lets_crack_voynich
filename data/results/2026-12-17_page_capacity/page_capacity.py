"""Minimum branching needed for I571 tails grouped by page side."""

from collections import defaultdict, Counter
from pathlib import Path
import csv, sys, argparse
import numpy as np

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent / "2026-12-17_contact_budget"))
from selectors_test import books, sites, save, build, score


def hands():
    info = defaultdict(set)
    with (ROOT.parents[1] / "corpus/tokens.tsv").open() as f:
        for t in csv.DictReader(f, delimiter="\t"):
            if t["kind"] == "P":
                info[t["page"]].add(t["hand"])
    return {p: tuple(sorted(h)) for p, h in info.items()}


def simple(tails, pages):
    by = defaultdict(set)
    for t, p in zip(tails, pages):
        for j, w in enumerate(t):
            by[p, t[:j]].add(w)
    return max(map(len, by.values())), sum(len(v) for (p, s), v in by.items() if not s), by


def prepare(tails):
    buckets = defaultdict(list)
    for i, t in enumerate(tails):
        for j, w in enumerate(t):
            buckets[t[:j]].append((i, w))
    data = []
    for p, g in buckets.items():
        labels = {w: i for i, w in enumerate(sorted(set(w for _, w in g)))}
        data.append((len(labels), p, g, labels))
    for n, p, g, labels in sorted(data, key=lambda x: (-x[0], x[1])):
        yield n, p, np.array([i for i, w in g]), np.array([labels[w] for i, w in g])


def measure(tables, pages):
    high = total = 0
    for n, p, ix, w in tables:
        # Even the union of all pages bounds every individual page.
        if n <= high and total:
            break
        counts = np.bincount(pages[ix] * n + w, minlength=n * (pages.max() + 1)).reshape(-1, n)
        required = np.count_nonzero(counts, axis=1)
        high = max(high, int(required.max()))
        if not p:
            total = int(required.sum())
    assert total > 0
    return high, total


def run(out):
    info = hands()
    rng = np.random.default_rng(572)
    results = []
    details = []
    for sample, book in books():
        rows = list(sites(book))
        tails = [r[3] for r in rows]
        names, pages = np.unique([r[0] for r in rows], return_inverse=True)
        blocks = defaultdict(list)
        for i, k in enumerate(pages):
            blocks[info[names[k]]].append(i)
        print(sample, len(rows), len(names), [(x, len(v)) for x, v in sorted(blocks.items())])
        tables = list(prepare(tails))
        prepared = build(tails)
        need, total, by = simple(tails, pages)
        print("actual", need, total)
        for page, name in enumerate(names):
            n, p, choices = min(((-len(s), p, s) for (k, p), s in by.items() if k == page), key=lambda x: x[:2])
            details.append(
                dict(
                    sample=sample,
                    page=name,
                    hand=",".join(info[name]),
                    sites=int((pages == page).sum()),
                    first=len(by[page, ()]),
                    need=-n,
                    prefix=" ".join(p) or "-",
                    choices=" ".join(sorted(choices)),
                )
            )
            if -n == need:
                print(name, p, sorted(choices))
        for mode, groups in (("book", [np.arange(len(rows))]), ("hand", [np.array(x) for x in blocks.values()])):
            part = []
            for draw in range(1000):
                shuffled = pages.copy()
                if draw:
                    for idx in groups:
                        shuffled[idx] = rng.permutation(pages[idx])
                a, b = measure(tables, shuffled)
                if draw < 3:
                    assert (a, b) == simple(tails, shuffled)[:2]
                if not draw:
                    assert (a, b) == (need, total)
                misses = score(prepared, shuffled)
                assert (a <= 17) == (misses == 0)
                part.append(dict(sample=sample, mode=mode, draw=draw, need=a, first=b, miss17=misses))
            results.extend(part)
            null = part[1:]
            print(
                mode,
                "zero",
                sum(d["miss17"] == 0 for d in null),
                "need",
                sorted(Counter(d["need"] for d in null).items()),
                "at_most_actual",
                sum(d["need"] <= need for d in null),
                "first_median",
                int(np.median([d["first"] for d in null])),
                "first_at_most_actual",
                sum(d["first"] <= total for d in null),
            )
    save(out / "sides.tsv", details)
    save(out / "deals.tsv", results)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out", type=Path, default=ROOT)
    run(p.parse_args().out)
