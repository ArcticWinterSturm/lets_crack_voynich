"""Join all closed intervals from the first to the last known one per fragment."""

import ast
import itertools
import json
import re
import sys
from collections import Counter, defaultdict
from functools import lru_cache
from pathlib import Path

import echo_data
from echo_data import A, B, C, compact, corpus
from latin_free import cases
from latin_more import observations
from latin_next import ORIGIN, read_graph, reader


def seeds():
    for l in Path(echo_data.__file__).with_name("latin_free_run.txt").read_text().splitlines():
        if l.startswith("passed"):
            pair, a, b, c = map(ast.literal_eval, re.findall(r"\([0-9, ]+\)", l))
            yield pair, a, b, c


def spans(target, reading="remotefox"):
    for loc, _, z in corpus(reading):
        x = compact("".join(z))
        pos = [m.start() for m in re.finditer("q", x)]
        words = tuple(x[i:j] for i, j in itertools.pairwise(pos))
        indices = [i for i, w in enumerate(words) if w in target]
        if len(indices) > 1:
            yield loc, words[indices[0] : indices[-1] + 1]


def machine(pair):
    arcs = read_graph(*pair)

    @lru_cache(None)
    def step(starts, w, key):
        sets = [set() for _ in range(len(w) + 1)]
        for u, j in starts:
            sets[0].add((u, j, 0))
        for i, c in enumerate(w):
            for u, j, k in sets[i]:
                if key and k >= len(key):
                    continue
                for v, d, z in arcs[u, c]:
                    l = (j + d) % 17
                    if key and key[k] != l:
                        continue
                    if w.startswith(z, i):
                        sets[i + len(z)].add((v, l, k + 1 if key else 0))
        return frozenset((u, j) for u, j, k in sets[-1] if not key or k == len(key))

    @lru_cache(None)
    def run(seq, items):
        keys = dict(items)
        s = ORIGIN
        for w in seq:
            s = step(s, w, keys.get(w))
            if not s:
                return False
        return any(arcs[u, "q"] for u, j in s)

    return run


def solve(op, edges):
    # Count exact extensions, retaining a witness without enumerating the
    # Cartesian product for unconstrained variables.
    links = defaultdict(set)
    for x, y in edges:
        links[x].add(y)
        links[y].add(x)
    left = set(op)
    n = 1
    example = {}
    while left:
        root = min(left)
        seen = set()

        def visit(x, parent, k):
            total = 1
            ex = {x: k}
            kids = sorted(links[x] - {parent})
            for y in kids:
                path = edges.get((x, y))
                ways = 0
                for l in op[y]:
                    if (k, l) in path if path is not None else (l, k) in edges[y, x]:
                        q, d = visit(y, x, l)
                        if not ways and q:
                            ex.update(d)
                        ways += q
                total *= ways
            return total, ex

        def tree(x, parent, seen=seen):
            assert x not in seen
            seen.add(x)
            for y in links[x] - {parent}:
                tree(y, x)

        tree(root, None)
        left -= seen
        ways = 0
        for k in op[root]:
            count, m = visit(root, None, k)
            if not ways and count:
                example.update(m)
            ways += count
        n *= ways
    return n, example


def main(directory):
    tests = list(observations())
    vocab = {A, B, C} | {w for _, x, w, y in tests}
    samples = list(spans(vocab))
    other = set(spans(vocab, "zl"))
    double = list(cases())
    print(
        "spans",
        len(samples),
        "closed pair types",
        len(double),
        "matches in second reading",
        sum(t in other for t in samples),
    )
    print("sizes", sorted(Counter(len(z) for loc, z in samples).items()))
    out = []
    total = Counter()
    for pair in sorted({s[0] for s in seeds()}):
        run = machine(pair)
        get = reader(*pair)
        good = [(loc, z) for loc, z in samples if run(z, ())]
        print(pair, "eligible", len(good), flush=True)
        for loc, z in samples:
            if not run(z, ()):
                print("blocked", loc, *z, "q", "also second reading", (loc, z) in other)
        for num, (p, a, b, c) in enumerate(seeds()):
            if p != pair:
                continue
            mapping = {A: a, B: b, C: c}
            op = {}
            for loc, left, w, right in tests:
                if w == "qotey":
                    cand = get(((A, a),) * 3, w, ((C, c),) * 2)
                elif w == "qotedy":
                    cand = get(((A, a),), w, ((A, a), (A, a), (C, c)))
                else:
                    cand = get(((left, mapping[left]),), w, ((right, mapping[right]),))
                op[w] = cand[:]
            edges = {}
            for label, items in [("pairs", [("ref", z) for z in double]), ("joined", good)]:
                filters = defaultdict(list)
                for loc, z in items:
                    filters[tuple(sorted(set(z) & set(op)))].append((loc, z))
                for group in sorted(filters, key=len):
                    assert len(group) <= 2
                    for loc, z in filters[group]:
                        allowed = set()
                        for ks in itertools.product(*(op[w] for w in group)):
                            choose = mapping | dict(zip(group, ks))
                            if run(z, tuple((w, choose[w]) for w in sorted(set(z) & set(choose)))):
                                allowed.add(ks)
                        if len(group) == 2:
                            allowed &= edges.get(group, allowed)
                            edges[group] = allowed
                        for i, w in enumerate(group):
                            op[w] = sorted({ks[i] for ks in allowed})
                        assert allowed
                n, example = solve(op, edges)
                assert n
                total[label] += n
                print("seed", num, label, n, flush=True)
            witness = mapping | example
            assert all(run(z, tuple(sorted(witness.items()))) for loc, z in good)
            assert all(run(z, tuple(sorted(witness.items()))) for z in double)
            out.append(
                (pair, mapping, op, [(x, y, sorted(allowed)) for (x, y), allowed in sorted(edges.items())], witness)
            )
    print("base assignments", len(out), "extensions", dict(total), flush=True)
    (directory / "joined.json").write_text(json.dumps(out))


if __name__ == "__main__":
    main(Path(sys.argv[1]))
