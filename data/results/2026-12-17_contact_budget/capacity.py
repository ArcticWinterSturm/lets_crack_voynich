"""Fit unrestricted continuation trees with a limited number of input slots at every node."""

from pathlib import Path
from collections import Counter, defaultdict
from itertools import product, combinations
from random import Random
import sys, argparse, csv

ROOT = Path(__file__).resolve().parent
OLD = ROOT.parent / "2026-12-17_copy_memory"
sys.path.insert(0, str(OLD))
from counts import books, contacts, runs, save


def panel(book):
    for group in runs(book):
        seq = [(z, w) for z, w, *_ in contacts(group, "all")]
        for i, (z, w) in enumerate(seq[:-1]):
            if z == "qo":
                yield group[0]["page"], seq[i + 1 :]


def split(t, e, ic, bench):
    result = []
    for z, w in t:
        if z == "e":
            if e == "mark":
                result.append(("e", w))
            elif e == "unit":
                result.append((w, w))
            else:
                if e == "left" and len(w) > 1 and result and result[-1][1] in ("k", "t"):
                    u = result.pop()[1] + "e"
                    result.append((u, u))
                    w = w[1:]
                result.extend([("e", "e")] * len(w))
        elif z == "ain" and ic == "mark" or z in ("k", "t", "p", "f") and bench == "mark":
            result.append((z, w))
        else:
            result.append((w, w))
    assert "".join(w for _, w in t) == "".join(w for _, w in result)
    return tuple(result)


def clipped(row):
    for i, (z, w) in enumerate(row):
        if w == "qo":
            return row[: i + 1]
    return row


def merge(a, b, n):
    if a is None:
        return b
    return [max(a[j] + b[k - j] for j in range(k + 1)) for k in range(n + 1)]


def fit(rows, cap=17, n=4, j=0, root=None, unlimit_first=False):
    if len(rows) < 2 and root is None:
        return len(rows), [0] + [len(rows)] * n
    choices = defaultdict(lambda: defaultdict(list))
    ends = 0
    for row in rows:
        if len(row) == j:
            ends += 1
        else:
            z, w = row[j]
            choices[z][w].append(row)
    groups = []
    need = []
    for z, group in choices.items():
        scores = None
        used = 0
        for w, child in group.items():
            size, b = fit(child, cap, n, j + 1)
            used += size
            scores = merge(scores, b, n)
        groups.append(scores)
        need.append(used)
        if root is not None:
            root[z] = (sum(map(len, group.values())), used, Counter({w: len(v) for w, v in group.items()}))
    limit = max(1, len(groups)) if unlimit_first else cap
    exact = max([1, (sum(need) + limit - 1) // limit] + need)
    if len(groups) <= limit:
        vals = [0] + [ends + sum(g[k] for g in groups) for k in range(1, n + 1)]
    else:
        vals = [0]
        for k in range(1, n + 1):
            # One basic contact can be assigned at most once per tree.
            budget = k * limit
            row = [0] * (budget + 1)
            for g in groups:
                row = [max(row[b - u] + g[u] for u in range(min(k, b) + 1)) for b in range(budget + 1)]
            vals.append(ends + row[-1])
    assert (exact <= n) == (vals[-1] == len(rows))
    return exact, vals


def possible(rows, cap):
    # For one tree each basic prefix defines a partial function.
    branches = defaultdict(dict)
    for row in rows:
        for i, (z, w) in enumerate(row):
            mapping = branches[row[:i]]
            if mapping.setdefault(z, w) != w or len(mapping) > cap:
                return False
    return True


def check():
    rng = Random(571)
    for case in range(120):
        cap = rng.randrange(1, 4)
        rows = [
            tuple((rng.randrange(4), rng.randrange(2)) for _ in range(rng.randrange(5)))
            for _ in range(rng.randrange(1, 8))
        ]
        n = len(rows)
        exact, vals = fit(rows, cap, n)
        # Try every subset as one tree, then cover by disjoint subsets.
        ok = [possible([rows[j] for j in range(n) if (s >> j) & 1], cap) for s in range(1 << n)]
        low = [0]
        for mask in range(1, 1 << n):
            sub = mask
            best = n
            while sub:
                if ok[sub]:
                    best = min(best, 1 + low[mask ^ sub])
                sub = (sub - 1) & mask
            low.append(best)
        assert exact == low[-1]
        assert vals == [max(s.bit_count() for s, v in enumerate(low) if v <= k) for k in range(n + 1)]
    print("subset checks", 120)


def run(out):
    check()
    with (OLD / "edits.tsv").open() as f:
        previous = {
            r["sample"]: r
            for r in csv.DictReader(f, delimiter="\t")
            if (r["mask"], r["scope"], r["domain"], r["filter"]) == ("all", "full", "book", "raw")
        }
    result = []
    starts = []
    exceptions = []
    for sample, book in books():
        data = list(panel(book))
        for e, ic, bench in product(("mark", "unit", "repeat", "left"), ("mark", "unit"), ("mark", "unit")):
            key = dict(sample=sample, e=e, i=ic, bench=bench)
            full = [split(t, e, ic, bench) for page, t in data]
            if e == ic == bench == "mark":
                states, v = fit(full, cap=1000)
                old = previous[sample]
                assert states == int(old["trees"]) and all(
                    len(data) - v[k] == int(old["miss" + str(k)]) for k in (1, 2, 4)
                )
            for scope, rows in [("full", full), ("closed", [clipped(r) for r in full])]:
                root = {}
                required, v = fit(rows, root=root)
                if scope == "closed":
                    for z, (sites, use, c) in sorted(root.items()):
                        starts.append(
                            dict(
                                **key,
                                basic=z,
                                sites=sites,
                                branches=use,
                                outputs=" ".join(f"{w}={n}" for w, n in sorted(c.items())),
                            )
                        )
                tag = dict(**key, scope=scope)

                def report(domain, count, states, scores):
                    row = dict(
                        **tag,
                        domain=domain,
                        sites=count,
                        trees=states,
                        **{f"miss{k}": count - scores[k] for k in (1, 2, 4)},
                    )
                    result.append(row)
                    if scope == "closed" and domain == "book":
                        print(*row.values(), len(root), sum(x[1] for x in root.values()))

                report("book", len(rows), required, v)
                loose, u = fit(rows, unlimit_first=True)
                report("free_first", len(rows), loose, u)
                by = defaultdict(list)
                for (page, _), row in zip(data, rows):
                    by[page].append(row)
                groups = []
                for page, ss in by.items():
                    states, vals = fit(ss)
                    groups.append((states, vals))
                    if states > 4:
                        exceptions.append(dict(**tag, page=page, sites=len(ss), trees=states, miss4=len(ss) - vals[4]))
                report("side", len(rows), max(g[0] for g in groups), [sum(c) for c in zip(*(g[1] for g in groups))])
    save(out / "capacity.tsv", result)
    save(out / "contacts.tsv", starts)
    save(out / "sides.tsv", exceptions)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out", type=Path, default=ROOT)
    run(p.parse_args().out)
