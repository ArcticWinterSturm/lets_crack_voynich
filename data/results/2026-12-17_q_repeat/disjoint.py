"""Count disjoint q witnesses selected without looking at the reference books."""

from collections import defaultdict, Counter
from reset_pairs import (
    ROOT,
    OLD,
    UNIT,
    D,
    W,
    read,
    corpus,
    lcp,
    collapse,
    group,
    counts,
    evaluate,
    save,
    fold,
    sources,
    argparse,
    Path,
)


def choose(records, book, norm, full):
    byline = defaultdict(list)
    for row in records:
        if row["sample"] != "agreement":
            continue
        w = tuple(row["units"].split())
        if norm:
            w = tuple(map(collapse, w))
        d = int(row["d"])
        if full and lcp(w, d) != W:
            continue
        loc = row["locus"]
        i = int(row["first_word"]) - 1
        start = sum(len(UNIT.findall(t["word"])) for t in book[loc][:i]) + int(row["first_unit"])
        line = tuple(u for t in book[loc] for u in UNIT.findall(t["word"]))
        stop = start + len(w)
        actual = line[start:stop]
        assert line[start - 1] == "q" and (tuple(map(collapse, actual)) if norm else actual) == w
        byline[loc].append((stop, start, w))
    for loc, sites in byline.items():
        end = 0
        for stop, start, w in sorted(sites):
            if start > end:
                yield dict(locus=loc, start=start, stop=stop, units=" ".join(w))
                end = stop


def run(out):
    records = read(out, "sites.tsv")
    book = corpus("zl")
    targets = {}
    ledger = []
    for norm in (False, True):
        for full in (False, True):
            name = ("normalized" if norm else "raw") + ("_full" if full else "_all")
            rows = list(choose(records, book, norm, full))
            ledger.extend(dict(sample=name, **r) for r in rows)
            freq = Counter(tuple(r["units"].split()) for r in rows)
            targets[name] = freq
            print(
                name,
                len(rows),
                "lines",
                len({r["locus"] for r in rows}),
                "pages",
                len({r["locus"].split(".")[0] for r in rows}),
                "top",
                freq.most_common(1),
            )
    save(out / "selected.tsv", ledger)
    results = []
    for info in read(OLD, "ranges.tsv"):
        if info["sample"] != "zl":
            continue
        name = info["book"]
        lang = name.split("_")[0]
        seq = fold(next(b for b in sources.corpora.texts(lang) if b.name == name), lang)
        total = defaultdict(Counter)
        for d in range(1, D + 1):
            if not any(len(w) == d + W for c in targets.values() for w in c):
                continue
            avail = counts(seq, d)
            for sample, obs in targets.items():
                total[sample].update(evaluate(group(obs, d), avail))
        for sample, values in total.items():
            results.append(dict(book=name, sample=sample, **values))
    save(out / "disjoint.tsv", results)
    for sample in targets:
        sub = [r for r in results if r["sample"] == sample]
        print(
            sample,
            {k: min(r[k] for r in sub) for k in ("plain", "reset", "extra", "two", "three")},
            min((r["reset"], r["book"]) for r in sub)[1],
        )


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out", type=Path, default=ROOT)
    run(p.parse_args().out)
