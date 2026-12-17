"""Audit the two most constrained paths of the qo-left control."""

from collections import Counter
import numpy as np
from reset_units import ROOT, Path, LETTERS, read, save, fold, sources, common, L, supply, spell, argparse
from reset_controls import contexts, tokenize

BOOK = "italian_boccaccio_comento_inferno"
A = ("k", "e", "d", "y", "QO")
B = ("k+2", "e", "d", "y", "QO")


def freq(suffixes, ref):
    counts = Counter(common(s[:L], ref[:L]) for s in suffixes)
    return tuple(counts[i] for i in range(L + 1))


def observed(out):
    by_key = {(r["locus"], int(r["start"])): r for r in read(out, "selected.tsv") if r["sample"] == "raw_all"}
    tails = {A: [], B: []}
    # Rebuild the full tail independently from the recorded agreement line.
    from reset_pairs import corpus, UNIT

    book = corpus("zl")
    for loc, start, stop, views in contexts(out):
        gap, k = views["qo", "left"]
        if gap not in tails:
            continue
        row = by_key[loc, start]
        assert int(row["stop"]) == stop
        line = tuple(u for t in book[loc] for u in UNIT.findall(t["word"]))
        after = tokenize(line[stop - 5 :], "qo", "left", False)[:L]
        assert common(after, gap[:L]) == k
        tails[gap].append(after)
    return {(g, h): freq(tails[g], h) for g in tails for h in tails}


def short(need, have):
    return sum(max(0, a - b) for a, b in zip(need, have))


def run(out):
    need = observed(out)
    seq = np.array(fold(next(b for b in sources.corpora.texts("italian") if b.name == BOOK), "italian"))
    raw = "".join(LETTERS[x] for x in seq)
    ids, capacity = supply(seq, 5)
    options = {}
    groups = {}
    for g in (A, B):
        deficits = np.maximum(0, np.array(need[g, g]) - capacity).sum(axis=1)
        options[g] = [spell(i, 5) for i in ids[deficits == 0]]
        groups[g] = [
            (int(deficits[i]), spell(ids[i], 5))
            for i in np.argsort(deficits, kind="stable")
            if deficits[i] < min(sum(need[A, A]), sum(need[B, B]))
        ]
        print(g, options[g])
    tails = {}

    def following(s):
        if s not in tails:
            x = []
            j = raw.find(s)
            while 0 <= j <= len(raw) - len(s) - L:
                x.append(raw[j + len(s) : j + len(s) + L])
                j = raw.find(s, j + 1)
            tails[s] = x
        return tails[s]

    def bound(g, h, x, y):
        return short(need[g, h], freq(following(x), y))

    rows = []
    for a in options[A]:
        for b in options[B]:
            if a[0] == b[0]:
                continue
            for g, h, x, y in [(A, B, a, b), (B, A, b, a)]:
                assert bound(g, g, x, x) == 0
                have = freq(following(x), y)
                print(x, y, "need", need[g, h], "have", have, "short", short(need[g, h], have))
                for k in range(L + 1):
                    rows.append(dict(first=x, second=y, agreement=k, needed=need[g, h][k], available=have[k]))
    save(out / "links.tsv", rows)
    best = (min(sum(need[A, A]), sum(need[B, B])), "", "")
    tried = 0
    for u, a in groups[A]:
        if u >= best[0]:
            break
        assert u == bound(A, A, a, a)
        for v, b in groups[B]:
            if u + v >= best[0]:
                break
            if a[0] == b[0]:
                continue
            tried += 1
            first = max(u, bound(A, B, a, b))
            if first + v >= best[0]:
                continue
            second = max(v, bound(B, A, b, a))
            best = min(best, (first + second, a, b))
    assert best[0] < min(sum(need[A, A]), sum(need[B, B]))
    print("minimum joint lower bound", best, "out of", sum(need[A, A]) + sum(need[B, B]), "pairs examined", tried)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out", type=Path, default=ROOT)
    run(p.parse_args().out)
