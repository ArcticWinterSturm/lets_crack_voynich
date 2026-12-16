"""One fixed codebook. Necessary coverage constraints, integer certificates and witnesses."""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import product
from pathlib import Path
import random
import sys
import hashlib

import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
from export import b, layout

SCALE = 10**7


def pieces(inv):
    return tuple(sorted({''.join(u[a:z]) for k in b.K for w in inv[k]
                         for u in [w if isinstance(w, tuple) else b.units(w)]
                         for a in range(len(u)) for z in range(a+1, len(u)+1)}))


@lru_cache(maxsize=3)
def forbidden(code):
    index = {x: i for i, x in enumerate(code)}
    seen = defaultdict(list)
    bad = set()
    for i, x in enumerate(code):
        for j, y in enumerate(code):
            w = x+y
            if w in index:
                bad.add(frozenset((i, j, index[w])))
            for a, c in seen[w]:
                bad.add(frozenset((i, j, a, c)))
            seen[w].append((i, j))
    return sorted(tuple(sorted(s)) for s in bad)


def parses(word, index):
    def rec(start, path):
        if start == len(word):
            if len(path) >= 2:
                yield path
            return
        if len(path) == 4:
            return
        for z in range(start+1, len(word)+1):
            i = index.get(word[start:z])
            if i is not None:
                yield from rec(z, path + ((start, z, i),))
    yield from rec(0, ())


def problem(code, freq):
    index = {x: i for i, x in enumerate(code)}
    groups = Counter()
    support = Counter()
    full = 0
    for word, n in sorted(freq.items()):
        spans = [set() for _ in word]
        for path in parses(word, index):
            for start, z, i in path:
                for j in range(start, z):
                    spans[j].add(i)
        if not spans[0]:
            continue
        full += n
        for i in set.union(*spans):
            support[i] += n
        # A smaller set at another position implies the constraint for its superset.
        sets = set(map(frozenset, spans))
        key = tuple(sorted(tuple(sorted(s)) for s in sets if not any(t < s for t in sets)))
        groups[key] += n
    return groups, support, full


def relaxation(code, groups, reversible):
    n = len(code)
    rhs, ii, jj, vv = [], [], [], []

    def row(terms, value):
        for col, coeff in terms:
            ii.append(len(rhs))
            jj.append(col)
            vv.append(coeff)
        rhs.append(value)

    row(enumerate([1]*n), 17)
    for j, g in enumerate(groups, n):
        for pos in g:
            row([(j, 1)] + [(i, -1) for i in pos], 0)
    if reversible:
        for conflict in forbidden(code):
            row([(i, 1) for i in conflict], len(conflict)-1)
    c = [0]*n + list(groups.values())
    A = coo_matrix((vv, (ii, jj)), shape=(len(rhs), len(c))).tocsr()
    res = linprog(-np.array(c), A_ub=A, b_ub=rhs, bounds=(0, 1), method="highs-ds")
    assert res.success, res.message
    # For 0 <= x <= 1, Ax <= b and any y >= 0:
    # c.x <= b.y + sum(max(0, c-A^T y)). Use Python integers throughout the check.
    y = [max(0, round(-float(v)*SCALE)) for v in res.ineqlin.marginals]
    slack = [v*SCALE for v in c]
    for i, j, v in zip(ii, jj, vv):
        slack[j] -= v*y[i]
    budget = sum(v*u for v, u in zip(rhs, y)) + sum(max(0, s) for s in slack)
    assert type(budget) is int and abs(budget/SCALE + res.fun) < 0.01
    return budget, res.x[:n], hashlib.sha256(str(y).encode()).hexdigest()


def check_key(key, decode=False):
    seen = {}
    for length in (2, 3, 4):
        for msg in product(key, repeat=length):
            w = ''.join(msg)
            if w in seen:
                return (seen[w], msg)
            seen[w] = msg
    assert len(seen) == sum(len(key)**n for n in (2, 3, 4))
    return seen if decode else None


def witness(code, freq, weights, support, reversible):
    order = sorted(range(len(code)), key=lambda i: (-round(float(weights[i]), 9), -support[i], code[i]))
    if not reversible:
        return [code[i] for i in order[:17]], "top"
    if all(len(w) in (4, 6, 8) for w in freq):
        pairs = sorted({w[j:j+2] for w in freq for j in range(0, len(w), 2)})
        if len(pairs) == 17 and set(pairs) <= set(code):
            return pairs, "equal"
    chosen = []
    for i in order:
        add = chosen + [code[i]]
        if check_key(add) is None:
            chosen = add
            if len(chosen) == 17:
                return chosen, "greedy"
    equal = [s for s in code if len(s) == 2]
    equal.sort(key=lambda s: (-support[code.index(s)], s))
    return equal[:17], "fallback"


def category(w):
    if any(s in w for s in b.BENCH):
        return "gallows"
    if "ch" in w or "sh" in w:
        return "bench"
    return "other"


def score(name, inv, panels):
    code = pieces(inv)
    freq = Counter(panels[0])
    groups, support, full = problem(code, freq)
    out = dict(name=name, pieces=len(code), train=len(panels[0]), test=len(panels[1]), free=full)
    index = {s: i for i, s in enumerate(code)}
    fit = {}
    for kind in ("any", "rev"):
        rev = kind == "rev"
        budget, weights, sha = relaxation(code, groups, rev)
        table, method = witness(code, freq, weights, support, rev)
        out[kind+"_bound"] = budget // SCALE
        out[kind+"_scaled"] = budget
        out[kind+"_sha"] = sha
        assert len(table) == len(set(table)) == 17 and set(table) <= set(code)
        if rev:
            assert check_key(table) is None
        fit[kind] = {s: i for i, s in enumerate(table)}
        out[kind+"_method"] = method
        out[kind+"_table"] = ','.join(table)
    rows = []
    for fold, words in zip(("train", "test"), panels):
        stats = defaultdict(Counter)
        for word, count in sorted(Counter(words).items()):
            for k, table in dict(free=index, **fit).items():
                yes = next(parses(word, table), None) is not None
                for group in ("all", category(word)):
                    stats[group][k] += count*yes
            for group in ("all", category(word)):
                stats[group]["size"] += count
        for cat in ("all", "gallows", "bench", "other"):
            s = stats[cat]
            rows.append(dict(name=name, fold=fold, group=cat, tokens=s["size"],
                             free=s["free"], any=s["any"], rev=s["rev"]))
        for k in ("free", "any", "rev"):
            out[k+"_"+fold] = stats["all"][k]
    assert out["free_train"] == out["free"]
    assert out["rev_train"] <= out["rev_bound"] <= out["any_bound"] <= full
    assert out["any_train"] <= out["any_bound"]
    return out, rows


def plants(root):
    latin = b.latin17.fold(Path("period/latin_bacon_secretum_secretorum.txt").read_text().lower())
    split = layout()[0]
    inv = b.inventory()
    code = pieces(inv)
    doubles = sorted((x, y, x+y) for x in code for y in code if x != y and x+y in code)
    for i in range(8):
        rng = random.Random(535100+i)
        sizes = [rng.randrange(2, 5) for _ in split]
        key = rng.sample([p for p in code if len(p) == 2], 17)
        msgs, pos = [], 0
        for n in sizes:
            msgs.append(tuple(latin[j % len(latin)] for j in range(pos, pos+n)))
            pos += n
        def encode(alphabet):
            return [''.join(alphabet[j] for j in msg) for msg in msgs]
        words = encode(key)
        lookup = check_key(key, decode=True)
        assert isinstance(lookup, dict)
        assert all(tuple(key.index(p) for p in lookup[w]) == m for w, m in zip(words, msgs))
        bad = list(rng.choice(doubles))
        bad.extend(rng.sample([x for x in code if x not in bad], 14))
        rng.shuffle(bad)
        broken = encode(bad)
        collision = check_key(bad)
        assert collision is not None
        a, c = collision
        assert a != c and ''.join(a) == ''.join(c)
        record = dict(name="plant"+str(i), letters=pos, key=','.join(key), bad_key=','.join(bad),
                      bad_sha=hashlib.sha256(' '.join(broken).encode()).hexdigest(),
                      first='+'.join(a), second='+'.join(c), writing=''.join(a))
        panels = [[w for w, j in zip(words, split) if j == f] for f in (0, 1)]
        yield record, inv, panels


def dealt(inv, seed):
    rng = random.Random(seed)
    result = {}
    for k in b.K:
        names = sorted(set(inv[k]))
        chars = [u for w in names for u in b.units(w)]
        rng.shuffle(chars)
        source = iter(chars)
        by = {w: tuple(next(source) for _ in b.units(w)) for w in names}
        assert not list(source)
        result[k] = [by[w] for w in inv[k]]
    return result


def sources(root):
    for name, inv, panels, _ in b.inputs(root, "target"):
        yield name, inv, panels
        if name == "real":
            rng = random.Random(535500)
            assert Counter(rng.sample(panels[0], len(panels[0]))) == Counter(panels[0])
            assert pieces({k: rng.sample(inv[k], len(inv[k])) for k in b.K}) == pieces(inv)
            for i in range(8):
                yield "deal"+str(i), dealt(inv, 535300+i), panels


def main(root, group):
    results, details, keys = [], [], []
    def fit(name, inv, panels):
        out, rows = score(name, inv, panels)
        results.append(out)
        details.extend(rows)
        print(name, *(out[k] for k in ("free", "any_bound", "rev_bound", "any_train",
                                       "rev_train", "free_test", "rev_test")), flush=True)
        return out
    if group == "plant":
        for record, inv, panels in plants(root):
            out = fit(record["name"], inv, panels)
            keys.append(record)
            assert out["rev_train"] == out["train"] and out["rev_test"] == out["test"]
        assert len(keys) == 8
        b.write(root / "keys.tsv", keys)
    else:
        assert group == "target" and (root / "passed").exists()
        for name, inv, panels in sources(root):
            fit(name, inv, panels)
        assert len(results) == 41
    b.write(root / (group+"_scores.tsv"), results)
    b.write(root / (group+"_benches.tsv"), details)
    if group == "plant":
        (root / "passed").write_text("8/8 valid, 8/8 rejected\n")


if __name__ == "__main__":
    main(Path(sys.argv[1]), sys.argv[2])
