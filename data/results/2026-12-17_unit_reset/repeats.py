"""Necessary repetition counts following a fixed q reset, independent of the key."""

from collections import Counter
import numpy as np
from alphabet import ROOT, Path, LETTERS, save, argparse, corpus, runs, units
from writer17 import read, latin17, sources

DEPTH = 12


def samples():
    zl = corpus("zl")
    it = corpus("it")
    both = {}
    # A matched slot must have a matching spelling, not just a
    # matching line. A new group starts across either uncertain gap.
    for locus, line in zl.items():
        alt = it.get(locus, [])
        both[locus] = [
            dict(
                r,
                clean=r["clean"] and i < len(alt) and alt[i]["clean"] and alt[i]["word"] == r["word"],
                space=r["space"] and i < len(alt) and alt[i]["space"],
            )
            for i, r in enumerate(line)
        ]
    return {name: [units(g) for g in runs(data)] for name, data in (("zl", zl), ("agreement", both))}


def after_q(seqs):
    counts = [Counter() for _ in range(DEPTH)]
    for seq in seqs:
        for i, w in enumerate(seq):
            if w == "q":
                for k in range(min(DEPTH, len(seq) - i - 1)):
                    counts[k][seq[i + 1 : i + k + 2]] += 1
    return counts


def top(data):
    return [np.array(sorted(c.values(), reverse=True), dtype=np.int64) for c in data]


def possible(seq, rank):
    # Base-17 rolling encoding is injective at all depths used here.
    assert 17**DEPTH < 2**63 and len(seq) >= DEPTH
    a = np.asarray(seq, dtype=np.int64)
    code = np.zeros_like(a)
    for k in range(DEPTH):
        code = code[: len(a) - k] * 17 + a[k:]
        if k < 4:
            freq = np.bincount(code)
        else:
            ordered = np.sort(code)
            freq = np.diff(np.r_[0, np.flatnonzero(ordered[1:] != ordered[:-1]) + 1, len(ordered)])
        take = min(rank[k], len(freq))
        first = np.sort(np.partition(freq, len(freq) - take)[-take:])[::-1]
        yield np.pad(first, (0, rank[k] - take))


def fold(book, lang):
    return [
        k
        for line in sources.corpora.words(lang, tokenizer="model", only=book.name)
        for word in line
        for k in latin17.fold(word)
    ]


def check(out):
    data = read(out, "trace.tsv")
    target = after_q([tuple(r["unit"] for r in data)])
    obs = top(target)
    plain = [LETTERS.index(r["input"]) for r in data]
    for k, counts in enumerate(possible(plain, [len(v) for v in obs])):
        direct = Counter(tuple(plain[i : i + k + 1]) for i in range(len(plain) - k))
        assert np.array_equal(counts, np.array(sorted(direct.values(), reverse=True)[: len(counts)]))
        assert (counts >= obs[k]).all()
    # Check that the generated correspondence really is one-to-one.
    for k in range(1, DEPTH + 1):
        links = set()
        for i in range(len(data) - k):
            if data[i]["unit"] == "q":
                links.add((tuple(r["unit"] for r in data[i + 1 : i + k + 1]), tuple(plain[i + 1 : i + k + 1])))
        assert len(links) == len({x for x, y in links}) == len({y for x, y in links})
    print("planted reset checked", len(data), "letters", DEPTH, "depths")


def run(out):
    check(out)
    groups = samples()
    target = {}
    n = sum(map(len, groups["zl"]))
    rows = []
    for name, seqs in groups.items():
        stats = after_q(seqs)
        print(name, "units", sum(map(len, seqs)), "q", sum(x.count("q") for x in seqs))
        for k, c in enumerate(stats):
            w, m = c.most_common(1)[0]
            rows.append(
                dict(
                    sample=name,
                    depth=k + 1,
                    sites=c.total(),
                    types=len(c),
                    prefix=" ".join(w),
                    largest=m,
                    ten=sum(v for _, v in c.most_common(10)),
                )
            )
        target[name] = top(stats)
    save(out / "prefixes.tsv", rows)
    rank = [max(len(x), len(y)) for x, y in zip(*target.values())]
    scores = []
    for lang in ("latin", "italian"):
        for book in sources.corpora.texts(lang):
            seq = fold(book, lang)
            for mode in (["whole", "equal"] if len(seq) >= n else ["short"]):
                use = seq[:n] if mode == "equal" else seq
                for d, available in enumerate(possible(use, rank)):
                    for name, v in target.items():
                        needed = v[d]
                        given = available[: len(needed)]
                        deficit = int(np.maximum(needed - given, 0).sum())
                        scores.append(
                            dict(
                                sample=name,
                                language=lang,
                                book=book.name,
                                mode=mode,
                                n=len(use),
                                depth=d + 1,
                                max_available=given[0],
                                max_needed=needed[0],
                                ten_available=given[:10].sum(),
                                ten_needed=needed[:10].sum(),
                                deficit=deficit,
                            )
                        )
    save(out / "books.tsv", scores)
    for name in target:
        for mode in ("whole", "equal"):
            subset = [r for r in scores if r["sample"] == name and r["mode"] == mode]
            print(
                name,
                mode,
                len(subset) // DEPTH,
                "deficits",
                [sum(r["deficit"] > 0 for r in subset if r["depth"] == d) for d in range(1, DEPTH + 1)],
            )
            best = {b: max(r["deficit"] for r in subset if r["book"] == b) for b in {r["book"] for r in subset}}
            print("best", min(best.items(), key=lambda x: (x[1], x[0])), "passing", sum(v == 0 for v in best.values()))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=ROOT)
    run(parser.parse_args().out)
