"""Optimistic prefix matching with every branch kept through a fixed depth."""

from collections import Counter, defaultdict
from itertools import permutations
import numpy as np
from scipy.optimize import linear_sum_assignment
from nested import (
    ROOT,
    Path,
    argparse,
    save,
    read,
    samples,
    after_q,
    fold,
    sources,
    LETTERS,
    collapse,
    profile,
    best,
    build,
)


def shape(counter):
    """Trie with names removed and sibling multiplicities preserved."""
    root = {}
    for word, n in counter.items():
        node = root
        for c in word[:-1]:
            node = node.setdefault(c, {})
        node[word[-1]] = int(n)

    def dump(node):
        if not isinstance(node, dict):
            return node
        return tuple(sorted((dump(child) for child in node.values()), reverse=True))

    return dump(root)


def align(a, b):
    # At the last level optimal matching is a sorted pairing.
    # Cache identical subtree shapes for all target samples of a book.
    if len(a) == 1:
        return int(b[0].max())
    take = linear_sum_assignment(b, maximize=True)
    return int(b[take].sum())


def optimum(targets, source):
    from functools import lru_cache

    @lru_cache(None)
    def match(a, b):
        if isinstance(a[0], int):
            return sum(map(min, a, b))
        if len(a) == 1:
            return max(match(a[0], y) for y in b)
        if len(b) == 1:
            return max(match(x, b[0]) for x in a)
        return align(a, np.array([[match(x, y) for y in b] for x in a]))

    result = [match(t, source) for t in targets]
    match.cache_clear()
    return result


def source_tree(seq, d, width):
    x = np.zeros(len(seq) - d + 1, dtype=np.int64)
    for k in range(d):
        x *= width
        x += seq[k : k + len(x)]
    ids, n = np.unique(x, return_counts=True)
    items = dict(zip(map(int, ids), map(int, n)))
    for i in range(d):
        groups = defaultdict(list)
        for k, v in items.items():
            groups[k // width].append(v)
        items = {k: tuple(sorted(group, reverse=True)) for k, group in groups.items()}
    return items[0]


def check(out):
    def brute(a, b):
        if isinstance(a, int):
            return min(a, b)
        if len(a) > len(b):
            a, b = b, a
        return max(sum(brute(x, y) for x, y in zip(a, order)) for order in permutations(b, len(a)))

    rng = np.random.default_rng(3563)
    for _ in range(90):
        data = rng.integers(3, size=24)
        given = Counter(tuple(data[i : i + 3]) for i in range(len(data) - 2))
        a = shape(Counter(tuple(i) for i in rng.integers(4, size=(18, 3))))
        b = source_tree(data, 3, 3)
        assert b == shape(given)
        assert optimum([a], b)[0] == brute(a, b)
    rows = read(out, "trace.tsv")
    after = after_q([tuple(t["unit"] for t in rows)])
    plain = np.array([LETTERS.index(t["input"]) for t in rows])
    for d in (3, 4):
        assert optimum([shape(after[d - 1])], source_tree(plain, d, 17))[0] == after[d - 1].total()
    print("tree enumeration checks", 90, "plant depths", 3, 4, flush=True)


def run(out):
    check(out)
    groups = samples()
    size = sum(map(len, groups["zl"]))
    for label in list(groups):
        groups[label + "_collapsed"] = [tuple(map(collapse, g)) for g in groups[label]]
    stats = {name: after_q(g) for name, g in groups.items()}
    results = []
    for lang in ("latin", "italian"):
        for book in sources.corpora.texts(lang):
            seq = np.array(fold(book, lang))
            if len(seq) < size:
                continue
            for mode, use in (("whole", seq), ("equal", seq[:size])):
                tree = build(use, 4)
                for d in (3, 4):
                    full = [c[d - 1] for c in stats.values()]
                    trunk = tuple("okeedy"[:d])
                    loose = best(tree[:d], [profile(c, trunk) for c in full])
                    scores = optimum([shape(c) for c in full], source_tree(use, d, 17))
                    for name, v, score, relax in zip(groups, full, scores, loose):
                        assert score <= relax
                        results.append(
                            dict(
                                book=book.name,
                                language=lang,
                                n=len(use),
                                mode=mode,
                                sample=name,
                                depth=d,
                                sites=v.total(),
                                bound=score,
                                missed=v.total() - score,
                                spine_missed=v.total() - relax,
                            )
                        )
            print("done", book.name, flush=True)
    save(out / "tree.tsv", results)
    for mode in ("whole", "equal"):
        for sample in groups:
            print(
                mode,
                sample,
                [
                    min(
                        (r["missed"], r["book"])
                        for r in results
                        if r["sample"] == sample and r["mode"] == mode and r["depth"] == d
                    )
                    for d in (3, 4)
                ],
            )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=ROOT)
    run(parser.parse_args().out)
