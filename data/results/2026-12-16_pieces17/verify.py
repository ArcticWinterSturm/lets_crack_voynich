"""Verify the stored B certificates without a solver or the bounds module."""
from pathlib import Path
from collections import Counter, defaultdict
from itertools import combinations, product
import sys
import design as b

root = Path(sys.argv[1])
name, inv, panels, _ = next(b.inputs(root, "target"))
scores = b.read(root / "target_scores.tsv")[0]
assert name == scores["name"] == "real"
code = sorted({"".join(u[x:y]) for ring in inv.values() for word in ring
               for u in [b.units(word)] for x, y in combinations(range(len(u)+1), 2)})
ids = {w: i for i, w in enumerate(code)}
S = 10**7


def possible(word, alphabet):
    ways = [set() for _ in range(len(word)+1)]
    ways[0].add(0)
    for i, j in combinations(range(len(word)+1), 2):
        if word[i:j] in alphabet:
            ways[j].update(k+1 for k in ways[i])
    return ways[-1]


def constraints(freq):
    groups = Counter()
    for word, count in sorted(freq.items()):
        span = [set() for _ in word]
        for n in (1, 2, 3):
            for cuts in combinations(range(1, len(word)), n):
                pairs = list(zip((0,)+cuts, cuts+(len(word),)))
                if not all(word[i:j] in ids for i, j in pairs):
                    continue
                for i, j in pairs:
                    for t in range(i, j):
                        span[t].add(ids[word[i:j]])
        if all(span):
            groups[tuple(sorted({tuple(sorted(x)) for x in span if all(not y < x for y in span)}))] += count
    return groups


def conflicts():
    derivations = defaultdict(list)
    for a in code:
        derivations[a].append({ids[a]})
        for c in code:
            derivations[a+c].append({ids[a], ids[c]})
    return sorted({tuple(sorted(x | y)) for v in derivations.values() for x, y in combinations(v, 2)})


g = constraints(Counter(panels[0]))
assert sum(g.values()) == int(scores["free"])
for k in ("any", "rev"):
    cert = {int(r["row"]): int(r["weight"]) for r in b.read(root / ("dual_"+k+".tsv"))}
    assert min(cert.values()) >= 0
    tight = [-cert[0]] * len(code)
    cost = 17*cert[0]
    row = 1
    for sets, n in g.items():
        residual = n*S
        for indices in sets:
            v = cert.get(row, 0)
            row += 1
            residual -= v
            for i in indices:
                tight[i] += v
        cost += max(0, residual)
    if k == "rev":
        for indices in conflicts():
            v = cert.get(row, 0)
            row += 1
            cost += (len(indices)-1)*v
            for i in indices:
                tight[i] -= v
    assert min(cert) >= 0 and max(cert) < row
    cost += sum(max(0, x) for x in tight)
    assert cost == int(scores[k+"_scaled"])
    assert cost // S == int(scores[k+"_bound"])
    print(k, "certificate", cost, "/", S, "upper count", cost//S, "rows", row, "nonzero", len(cert))
    table = scores[k+"_table"].split(",")
    assert len(set(table)) == len(table) == 17 and set(table) <= set(code)
    outputs = {"".join(parts) for n in (2, 3, 4) for parts in product(table, repeat=n)}
    if k == "rev":
        assert len(outputs) == 88723
    print(k, table, "distinct outputs", len(outputs))
    for fold, words in zip(("train", "test"), panels):
        retained = sum(w in outputs for w in words)
        assert retained == int(scores[k+"_"+fold])
        print(fold, retained)

for fold, words in zip(("train", "test"), panels):
    by = defaultdict(Counter)
    for w, n in Counter(words).items():
        ways = possible(w, ids)
        status = ("covered" if ways & {2,3,4} else "impossible" if not ways else
                  "one_only" if ways == {1} else "one_or_long" if 1 in ways else "long_only")
        by[status][w] += n
    assert sum(by["covered"].values()) == int(scores["free_"+fold])
    for status in sorted(by):
        print(fold, status, sum(by[status].values()), sorted(by[status].items(), key=lambda p: (-p[1], p[0]))[:8])
