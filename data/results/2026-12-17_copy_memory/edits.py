"""Minimum exceptions when each starting state may use an arbitrary response tree."""

from collections import defaultdict
from itertools import product, combinations, takewhile
from random import Random
import csv, re
from counts import ROOT, Path, argparse, books, runs, contacts, save, MASKS
from forks import conflict

N = 17


def opt(rows, j=0, n=N):
    if len(rows) < 2:
        return [0] + [len(rows)] * n
    # Group by input, then by the written unit. Terminal samples
    # impose no further restrictions if at least one tree is available.
    children = defaultdict(lambda: defaultdict(list))
    ends = 0
    for row in rows:
        if j == len(row):
            ends += 1
        else:
            z, w = row[j]
            children[z][w].append(row)
    result = [0] + [ends] * n
    for group in children.values():
        a = None
        for subset in group.values():
            b = opt(subset, j + 1, n)
            if a is None:
                a = b
            else:
                a = [max(a[k - i] + b[i] for i in range(k + 1)) for k in range(n + 1)]
        result = [x + y for x, y in zip(result, a)]
    return result


def test():
    rng = Random(570)
    for it in range(90):
        rows = [
            tuple((rng.randrange(2), rng.randrange(3)) for _ in range(rng.randrange(6)))
            for _ in range(rng.randrange(1, 8))
        ]
        pairs = [(i, j) for i, j in combinations(range(len(rows)), 2) if conflict(rows[i], rows[j])]
        for k, best in enumerate(opt(rows, n=3)[1:], 1):
            # Zero discards a site. Every other colour gets one tree.
            actual = max(
                sum(bool(u) for u in seq)
                for seq in product(range(k + 1), repeat=len(rows))
                if all(not seq[i] or seq[i] != seq[j] for i, j in pairs)
            )
            assert best == actual
    print("brute force checks", 270)


def tails(book, mask):
    for group in runs(book):
        seq = [(z, w) for z, w, *_ in contacts(group, mask)]
        first = True
        for i, (z, w) in enumerate(seq):
            if z != "qo":
                continue
            t = tuple(seq[i + 1 :])
            if t:
                yield group[0]["page"], group[0]["locus"], first, t
            first = False


def clean(t, mask):
    if "eee" in "".join(w for z, w in t):
        return False
    for z, w in t:
        if re.fullmatch("ai{3,}n", w):
            return False
        if mask in ("e", "i") and re.fullmatch("c[ktpf]h", w):
            return False
    return True


def evaluate(data, mask, scope, filtering, domain):
    by = defaultdict(list)
    for page, line, first, t in data:
        if scope == "first" and not first:
            continue
        if scope == "gap":
            t = tuple(takewhile(lambda p: p[0] != "qo", t))
        if not t or filtering == "short" and not clean(t, mask):
            continue
        key = {"book": "*", "line": line, "side": page}[domain]
        by[key].append(t)
    curves = [opt(v) for v in by.values()]
    total = sum(map(len, by.values()))
    costs = [total - sum(c) for c in zip(*curves)]
    assert costs[N] == 0
    return dict(starts=total, groups=len(by), trees=costs.index(0), **{f"miss{k}": costs[k] for k in (1, 2, 4, 8, 17)})


def run(out):
    test()
    with (out / "forks.tsv").open() as f:
        ref = {(r["sample"], r["mask"], r["domain"]): int(r["bound"]) for r in csv.DictReader(f, delimiter="\t")}
    result = []
    for name, book in books():
        for mask in MASKS:
            data = list(tails(book, mask))
            for scope in ("full", "gap", "first"):
                for filtering in ("raw", "short"):
                    for domain in ("book", "side", "line"):
                        stats = evaluate(data, mask, scope, filtering, domain)
                        if (scope, filtering) == ("full", "raw"):
                            assert stats["trees"] == ref[name, mask, domain]
                        row = dict(sample=name, mask=mask, scope=scope, filter=filtering, domain=domain, **stats)
                        result.append(row)
                        if domain == "book" and filtering == "raw":
                            print(*row.values())
    save(out / "edits.tsv", result)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out", type=Path, default=ROOT)
    run(p.parse_args().out)
