"""Count edits to fit one deterministic orbit per repeated skeleton."""

from collections import Counter, defaultdict
from itertools import product
from functools import lru_cache
import numpy as np
from counts import ROOT, Path, argparse, books, runs, contacts, save


def chains(book, name, mode):
    for group in runs(book):
        line = group[0]["locus"]
        page = group[0]["page"]
        seq = list(contacts(group, "e"))
        base = [x[0] for x in seq]
        active = []

        def record():
            return dict(
                sample=name,
                mode=mode,
                page=page,
                line=line,
                positions=" ".join(x[0] for x in active),
                counts="".join(x[1] for x in active),
            )

        previous = -10
        for i, (w, _, pos, u) in enumerate(seq):
            if base[i : i + 3] != ["qo", "k", "e"]:
                continue
            val = str(len(seq[i + 2][1]))
            if "dy" in mode and base[i + 3 : i + 5] != ["d", "y"]:
                continue
            if "binary" in mode and val == "3":
                continue
            assert val in ("1", "2", "3")
            if active and not (i == previous + 5 and base[i - 2 : i] == ["d", "y"]):
                yield record()
                active = []
            active.append((f"{pos}/{u}", val))
            previous = i
        if active:
            yield record()


def trace(lab, go, start, n):
    t = ""
    for _ in range(n):
        t += lab[start]
        start = go[start]
    return t


def orbit(go):
    if len(set(go)) < len(go):
        return "function"
    i = go[0]
    for _ in range(len(go) - 1):
        if i == 0:
            return "permutation"
        i = go[i]
    return "cycle"


@lru_cache(None)
def tables(k, n):
    reps = {}
    for go in product(range(k), repeat=k):
        kind = orbit(go)
        for out in product("123", repeat=k):
            preds = tuple(sorted({trace(out, go, s, n) for s in range(k)}))
            reps.setdefault((kind, preds), ("".join(out), "".join(map(str, go))))
    return reps


def cost_matrix(words, k, kind):
    allowed = {
        "cycle": ["cycle"],
        "permutation": ["cycle", "permutation"],
        "function": ["cycle", "permutation", "function"],
    }[kind]
    uniq = {}
    for size in range(1, k + 1):
        for (c, preds), table in tables(size, max(map(len, words))).items():
            if c in allowed:
                uniq.setdefault(preds, table)
    costs = np.array(
        [[min(sum(a != b for a, b in zip(w, p)) for p in preds) for w in words] for preds in uniq], dtype=np.int32
    )
    return costs, list(uniq.values())


def fit(rows):
    words = sorted(set(r["counts"] for r in rows))
    for k in range(1, 5):
        for kind in ("cycle", "permutation", "function"):
            costs, models = cost_matrix(tuple(words), k, kind)
            for domain in ("shared", "page", "line"):
                bag = defaultdict(Counter)
                for r in rows:
                    bag[r.get(domain, "*")][r["counts"]] += 1
                groups = sorted(bag)
                weights = np.array([[bag[g][w] for g in groups] for w in words], dtype=np.int32)
                errors = costs @ weights
                low = errors.min(axis=0)
                bad = np.flatnonzero(low)
                show = low.argmax()
                idx = errors[:, show].argmin()
                out, go = models[idx]
                yield dict(
                    limit=k,
                    kind=kind,
                    domain=domain,
                    groups=len(groups),
                    errors=int(low.sum()),
                    affected=len(bad),
                    worst=groups[show],
                    edits=int(low[show]),
                    out=out,
                    go=go,
                )


def cover(words, cycles):
    n = max(map(len, words))
    labels = {trace(c, tuple(range(1, len(c))) + (0,), s, n) for c in cycles for s in range(len(c))}
    return all(any(t.startswith(w) for t in labels) for w in words)


def shortest(words, lower):
    # Every candidate with a 3 can be rotated so its first symbol is 3.
    alphabet = sorted(set("".join(words)))
    first = alphabet[-1]
    for size in range(lower, 18):
        for suffix in product(alphabet, repeat=size - 1):
            c = first + "".join(suffix)
            t = (c * (2 + max(map(len, words)) // size))[: size + max(map(len, words)) - 1]
            if all(w in t for w in words):
                assert cover(words, [c])
                return c
    raise ValueError(words)


def windows(words, n):
    return {w[i : i + n] for w in words for i in range(len(w) - n + 1)}


def run(out):
    detail = []
    summary = []
    for name, book in books():
        for mode in ("prefix", "dy", "binary", "binary_dy", "pair"):
            rows = list(chains(book, name, mode))
            if mode == "pair":
                rows = [r for r in rows if (r["line"], r["counts"]) in (("f75r.38", "22112"), ("f108v.40", "222"))]
                assert len(rows) == 2
            detail.extend(rows)
            counter = Counter(r["counts"] for r in rows)
            total = sum(len(r["counts"]) for r in rows)
            words = sorted(counter, key=lambda w: -len(w))
            maximal = [w for w in words if not any(w in t and w != t for t in words)]
            lower = len(
                [
                    p
                    for p in windows(words, 3) | windows(words, 2) | windows(words, 1)
                    if not any(t.startswith(p) and t != p for t in windows(words, 3) | windows(words, 2))
                ]
            )
            if mode == "prefix":
                assert lower == 10 and cover(words, ["1", "2", "112122", "23"])
            print(name, mode, total, dict(sorted(counter.items())), "lower", lower, "cycle", shortest(maximal, lower))
            for row in fit(rows):
                summary.append(dict(sample=name, mode=mode, marks=total, **row))
    save(out / "chains.tsv", detail)
    save(out / "orbits.tsv", summary)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out", type=Path, default=ROOT)
    run(p.parse_args().out)
