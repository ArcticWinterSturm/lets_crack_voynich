"""Post hoc. Which spellings cannot even occur inside an arbitrary string of wheel units?"""
from collections import Counter
from functools import lru_cache
from pathlib import Path
from itertools import combinations
import sys
import bounds as m

root = Path(sys.argv[1])
_, inv, panels, _ = next(m.b.inputs(root, "target"))
code = m.pieces(inv)
atoms = sorted({u for k in inv for w in inv[k] for u in m.b.units(w)})
assert set(atoms) <= set(code)
starts = {p[:i] for p in atoms for i in range(len(p)+1)}
ends = {p[i:] for p in atoms for i in range(len(p)+1)}
inside = {p[i:j] for p in atoms for i, j in combinations(range(len(p)+1), 2)}


@lru_cache(None)
def continuation(text):
    return text in starts or any(text.startswith(u) and continuation(text[len(u):]) for u in atoms)


@lru_cache(None)
def factor(w):
    return w in inside or any(w.startswith(s) and continuation(w[len(s):]) for s in ends)


# Cross-check with direct traversal of a machine whose states are unfinished UNIT suffixes.
def walk(w):
    states = set(ends)
    for c in w:
        choices = states.union(atoms) if "" in states else states
        states = {x[1:] for x in choices if x.startswith(c)}
    return bool(states)


index = {x: j for j, x in enumerate(code)}
print("UNIT spellings", *atoms)
rows = []
for fold, words in zip(("train", "test"), panels):
    bad = Counter()
    kinds = Counter()
    for w, count in sorted(Counter(words).items()):
        assert factor(w) == walk(w)
        minimal = {w[i:j] for i, j in combinations(range(len(w)+1), 2)
                   if not factor(w[i:j]) and factor(w[i+1:j]) and factor(w[i:j-1])}
        assert bool(minimal) == (not factor(w))
        if minimal:
            assert not next(m.parses(w, index), None)
            for x in minimal:
                bad[x] += count
            kinds["impossible"] += count
            kinds[m.category(w)] += count
            kinds["multiple"] += count*(len(minimal)>1)
            bench_pairs = {sign[j:j+2] for sign in m.b.BENCH if sign in w for j in (0, 1)}
            only = all("i" in x or x in bench_pairs for x in minimal)
            kinds["only_i_or_bench_pairs"] += count*only
            kinds["only_i"] += count*all("i" in x for x in minimal)
            kinds["only_bench_pairs"] += count*minimal.issubset(bench_pairs)
            kinds["contains_i"] += count*any("i" in x for x in minimal)
            kinds["gallows_or_i"] += count*(m.category(w) == "gallows" or any("i" in x for x in minimal))
        if w in ("aiin", "daiin", "qokain", "qokeedy", "chedy", "cthedy"):
            paths = ['+'.join(code[j] for _, _, j in path) for path in m.parses(w, index)]
            print(fold, w, count, "paths", len(paths), paths[:2], "forbidden", sorted(minimal))
    print(fold, len(words), "outside the factor language", dict(sorted(kinds.items())))
    print("shortest local obstructions", bad.most_common(12))
    rows.extend(dict(fold=fold, factor=x, tokens=bad[x]) for x in sorted(bad))
m.b.write(root / "obstructions.tsv", rows)
