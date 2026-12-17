"""Segmented shared-turn writers for the six selected paths. No language fit."""

from functools import lru_cache
from reset_pairs import ROOT, Path, LETTERS, save, argparse
from alphabet import WHEEL, ALL, match, steps
from reset_links import A, B

Q = "QO"
START = 52
PATHS = (A, B, ("k", "e", "y", Q), ("k+2", "e", "y", Q), ("t", "e", "d", "y", Q), ("t+2", "e", "d", "y", Q))
CUTS = {("q", "o"): Q, ("k", "e"): "k+2", ("t", "e"): "t+2"}


@lru_cache(None)
def cuts(j, r):
    x = WHEEL.on_spoke(j)[r]
    if x is None:
        return ()
    w = x.signs[x.under]
    tail = tuple(x.signs[x.under : x.under + 2])
    single = (w,) if w.isalpha() and w not in ("v", "q") else ()
    return single + ((CUTS[tail],) if tail in CUTS else ())


@lru_cache(None)
def options(h, s):
    row = [[] for c in LETTERS]
    for p, j in enumerate(steps(h, 0)[0][s]):
        assert j == (s + p - h) % 68
        for r in (1, 3, 4):
            for w in cuts(j if r == 1 else p, r):
                if w == Q:
                    assert j == START and r == 1
                el = (p, j, w)
                if el not in row[p % 17]:
                    row[p % 17].append(el)
    return row


def complete(h, s, bound):
    row = options(h, s)
    return match([[bound[s, k]] if (s, k) in bound else cell for k, cell in enumerate(row)], ALL)


def solve(h, paths, words):
    # State × residue chooses exactly one copy and output.
    # State × output has only one inverse. For prescribed strings
    # require one common injective letter-to-residue permutation.
    fixed = {}
    inverse = {}
    letters = {}
    digits = {}

    def search(i, j, s):
        if i == len(paths):
            return True
        if j == len(paths[i]):
            assert s == START
            return search(i + 1, 0, START)
        w = paths[i][j]
        c = words[i][j] if words else None
        if (s, w) in inverse:
            keys = [inverse[s, w]]
        elif c in letters:
            keys = [letters[c]]
        else:
            keys = range(17)
        for k in keys:
            if c is not None and (letters.get(c, k) != k or digits.get(k, c) != c):
                continue
            add = c is not None and c not in letters
            if add:
                letters[c] = k
                digits[k] = c
            try_new = (s, k) not in fixed
            for el in options(h, s)[k] if try_new else [fixed[s, k]]:
                if el[2] != w:
                    continue
                if try_new:
                    fixed[s, k] = el
                    inverse[s, w] = k
                if (not try_new or complete(h, s, fixed)) and search(i, j + 1, el[1]):
                    return True
                if try_new:
                    del fixed[s, k], inverse[s, w]
            if add:
                del letters[c], digits[k]
        return False

    if not search(0, 0, START):
        return None
    table = {s: complete(h, s, fixed) for s in sorted(ALL)}
    assert all(table.values())
    free = iter(sorted(set(range(17)) - set(digits)))
    for c in LETTERS:
        if c not in letters:
            letters[c] = next(free)
    assert len(set(letters.values())) == 17
    return table, letters


def residue(words):
    # Find normalized residues, independently of spoke contacts.
    order = list(dict.fromkeys("".join(words)))
    vals = {}

    def visit(i):
        if i == len(order):
            return True
        c = order[i]
        for x in range(17):
            if x in vals.values():
                continue
            vals[c] = x
            if all(
                any(a not in vals for a in word) or sum(vals[a] for a in word) % 17 == 0 for word in words
            ) and visit(i + 1):
                return True
            del vals[c]
        return False

    assert visit(0)
    return vals


def run(out):
    receipts = []
    traces = []
    contacts = []
    for r in (1, 3, 4):
        for j in sorted(ALL):
            x = WHEEL.on_spoke(j)[r]
            if x:
                item = tuple(x.signs[x.under : x.under + 2])
                if item in CUTS or item == ("e", "e"):
                    contacts.append(dict(ring=r, spoke=j + 1, unit="".join(item)))
    save(out / "physical.tsv", contacts)
    print("cuts", contacts)
    for words in [("icual", "ellad"), ("icual", "entem")]:
        print("normalized residues", words, residue(words))
    for h in (18, 31):
        for lab, words in [("six", None), ("ellad", ("icual", "ellad")), ("entem", ("icual", "entem"))]:
            paths = PATHS if words is None else (A, B)
            result = solve(h, paths, words)
            print("home", h + 1, lab, "feasible", bool(result), flush=True)
            if result is None:
                continue
            table, perm = result
            byk = {k: c for c, k in perm.items()}
            for s, row in table.items():
                assert len(row) == len(set(el[2] for el in row.values())) == 17
                for k, (p, j, w) in sorted(row.items()):
                    assert p % 17 == k and (s + p - h) % 68 == j
                    ring = next(r for r in (1, 3, 4) if w in cuts(j if r == 1 else p, r))
                    receipts.append(
                        dict(
                            home=h + 1,
                            case=lab,
                            before=s + 1,
                            letter=byk[k],
                            spoke=p + 1,
                            ring=ring,
                            written=w,
                            after=j + 1,
                        )
                    )
            for i, path in enumerate(paths):
                s = START
                plain = ""
                for w in path:
                    (k,) = [k for k, el in table[s].items() if el[2] == w]
                    plain += byk[k]
                    s = table[s][k][1]
                assert s == START and sum(perm[c] - h for c in plain) % 17 == 0
                if words:
                    assert plain == words[i]
                traces.append(dict(home=h + 1, case=lab, units=" ".join(path), input=plain))
    save(out / "wheel_keys.tsv", receipts)
    save(out / "wheel_traces.tsv", traces)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out", type=Path, default=ROOT)
    run(p.parse_args().out)
