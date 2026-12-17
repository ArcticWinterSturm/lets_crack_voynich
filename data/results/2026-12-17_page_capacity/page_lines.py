"""Preserve repeated starts on a line and match the number of observations exactly."""

from page_capacity import ROOT, Path, defaultdict, Counter, argparse, csv, np, books, sites, save, hands
import re


def quires():
    info = defaultdict(set)
    with (ROOT.parents[1] / "corpus/tokens.tsv").open() as f:
        for t in csv.DictReader(f, delimiter="\t"):
            if t["kind"] == "P":
                info[t["page"]].add(t["quire"])
    return {p: tuple(sorted(h)) for p, h in info.items()}


def run(out):
    rng = np.random.default_rng(5721)
    hand = hands()
    quire = quires()
    details = []
    summary = []
    for name, book in books():
        by = defaultdict(Counter)
        for page, loc, _, t in sites(book):
            line = loc.rsplit(".", 1)[0]
            by[page, line][t[0]] += 1
        pages, idx = np.unique([p for p, l in by], return_inverse=True)
        counts = [(i, w, n) for i, c in enumerate(by.values()) for w, n in c.items()]
        owner = np.array([i for i, w, n in counts])
        units, edge = np.unique([w for i, w, n in counts], return_inverse=True)
        freq = np.array([n for i, w, n in counts])

        def stats(labels):
            x = labels[owner] * len(units) + edge
            n = np.bincount(x)
            return int(np.count_nonzero(n)), int(freq[n[x] == 1].sum())

        first, unseen = stats(idx)
        assert first == sum(len(set().union(*(c.keys() for (p, l), c in by.items() if p == page))) for page in pages)
        assert unseen == sum(
            v
            for (page, line), c in by.items()
            for w, v in c.items()
            if not any(w in other for (p, l), other in by.items() if page == p and line != l)
        )
        for mode in ("hand", "quire", "leaf"):
            groups = defaultdict(list)
            for i, ((page, line), c) in enumerate(by.items()):
                leaf = page[:-1] if re.fullmatch(r"f[0-9]+[rv]", page) else page
                extra = {"hand": "*", "quire": quire[page], "leaf": leaf}[mode]
                groups[sum(c.values()), hand[page], extra].append(i)
            blocks = [np.array(g) for g in groups.values() if len(set(idx[g])) > 1]
            movable = sum(sum(list(by.values())[i].values()) for g in blocks for i in g)
            lengths = np.array([sum(c.values()) for c in by.values()])
            trials = []
            for draw in range(1, 1000):
                changed = idx.copy()
                for g in blocks:
                    changed[g] = rng.permutation(idx[g])
                assert np.array_equal(np.bincount(changed, weights=lengths), np.bincount(idx, weights=lengths))
                a, b = stats(changed)
                trials.append((a, b))
                details.append(dict(sample=name, mode=mode, draw=draw, first=a, unseen=b))
            a, b = np.array(trials).T
            row = dict(
                sample=name,
                mode=mode,
                sites=int(freq.sum()),
                lines=len(idx),
                movable=movable,
                first=first,
                first_median=int(np.median(a)),
                first_le=int(sum(a <= first)),
                unseen=unseen,
                unseen_median=int(np.median(b)),
                unseen_le=int(sum(b <= unseen)),
            )
            print(*row.values())
            summary.append(row)
    save(out / "lines.tsv", summary)
    save(out / "line_deals.tsv", details)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out", type=Path, default=ROOT)
    run(p.parse_args().out)
