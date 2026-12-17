"""Upper bound on retained post-q sites in an arbitrary deterministic prefix tree."""

from collections import Counter
import re
import numpy as np
from repeats import ROOT, Path, save, read, samples, after_q, fold, sources, LETTERS, argparse

SPINE = tuple("okeedy")
K = len(LETTERS)


def profile(words, spine=SPINE):
    siblings = [Counter() for x in spine]
    exact = 0
    for w, n in words.items():
        assert len(w) == len(spine)
        for i, (a, b) in enumerate(zip(w, spine)):
            if a != b:
                siblings[i][a] += n
                break
        else:
            exact += n
    assert exact + sum(c.total() for c in siblings) == words.total()
    return [sorted(c.values(), reverse=True) for c in siblings], exact


def unrestricted(target):
    siblings, exact = target
    result = exact
    for branch in reversed(siblings):
        result = max(sum(branch[:K]), sum(branch[: K - 1]) + result)
    return result


def collapse(w):
    if re.fullmatch("ai+[nr]", w):
        return "aii" + w[-1]
    if re.fullmatch("c[ktpf]h", w):
        return w[1]
    return w


def build(seq, depth, width=K):
    # Return occurrence counts and parent indices. The last suffix
    # of each length contributes even if it cannot be extended.
    code = np.zeros(len(seq), dtype=np.int64)
    prev = np.array([0], dtype=np.int64)
    tree = []
    for d in range(depth):
        code = code[: len(seq) - d] * width + seq[d:]
        ids, counts = np.unique(code, return_counts=True)
        par = np.searchsorted(prev, ids // width)
        assert np.array_equal(prev[par], ids // width)
        tree.append((counts, par, ids % width, len(prev)))
        prev = ids
    return tree


def match_children(observed, counts, continuation):
    """counts and continuation are sorted by descending raw counts in each row."""
    width = counts.shape[1]
    target = np.zeros(width, dtype=np.int64)
    target[: min(width, len(observed))] = observed[:width]
    paired = np.minimum(counts, target)
    base = paired.sum(axis=1)
    # Reserve one slot at rank j for the spine. Every smaller count
    # shifts one rank up. Compute all changes with a reverse prefix sum.
    gain = np.minimum(counts[:, 1:], target[:-1]) - paired[:, 1:]
    result = continuation - paired
    result[:, :-1] += np.cumsum(gain[:, ::-1], axis=1)[:, ::-1]
    return base + np.maximum(0, result.max(axis=1))


def best(tree, targets, width=K):
    lower = [np.minimum(tree[-1][0], exact) for _, exact in targets]
    for i in reversed(range(len(tree))):
        counts, par, last, n = tree[i]
        raw = np.zeros((n, width), dtype=np.int64)
        raw[par, last] = counts
        order = np.argsort(raw, axis=1)[:, ::-1]
        sorted_counts = np.take_along_axis(raw, order, axis=1)
        for k, (siblings, _) in enumerate(targets):
            child = np.zeros_like(raw)
            child[par, last] = lower[k]
            assert np.all(lower[k] <= counts)
            lower[k] = match_children(siblings[i], sorted_counts, np.take_along_axis(child, order, axis=1))
    return [int(x[0]) for x in lower]


def brute(seq, observed, spine, width):
    # Small independent recursion over ALL partial injections.
    from itertools import permutations

    def visit(a, b):
        if len(a) == len(spine):
            return min(observed[a], sum(seq[i : i + len(b)] == b for i in range(len(seq) - len(b) + 1)))
        nexts = {w[len(a)] for w in observed if w[: len(a)] == a}

        def value(c, l):
            if c == spine[len(a)]:
                return visit(a + (c,), b + (l,))
            needed = sum(n for w, n in observed.items() if w[: len(a) + 1] == a + (c,))
            return min(needed, sum(seq[i : i + len(b) + 1] == b + (l,) for i in range(len(seq) - len(b))))

        # Pad with empty choices so every plaintext slot may remain unused.
        nexts.update(-i - 1 for i in range(width - len(nexts)))
        scores = {(c, l): value(c, l) for c in nexts for l in range(width)}
        return max(
            sum(scores[c, l] for l, c in enumerate(assignment))
            for assignment in permutations(nexts, min(width, len(nexts)))
        )

    return visit((), ())


def check(out):
    rng = np.random.default_rng(563)
    for _ in range(1000):
        seq = tuple(map(int, rng.integers(3, size=24)))
        words = Counter(tuple(r) for r in rng.integers(5, size=(28, 3)))
        spine = tuple(rng.integers(5, size=3))
        assert best(build(np.array(seq), 3, 3), [profile(words, spine)], 3)[0] == brute(seq, words, spine, 3)
    records = read(out, "trace.tsv")
    cipher = tuple(r["unit"] for r in records)
    seq = np.array([LETTERS.index(r["input"]) for r in records])
    words = after_q([cipher])[5]
    chosen = words.most_common(1)[0][0]
    assert best(build(seq, 6), [profile(words, chosen)])[0] == words.total()
    print("small brute checks", 1000, "real writer plant", words.total())


def run(out):
    check(out)
    groups = samples()
    size = sum(map(len, groups["zl"]))
    for label in list(groups):
        groups[label + "_collapsed"] = [tuple(map(collapse, g)) for g in groups[label]]
    stats = {name: after_q(g) for name, g in groups.items()}
    demands = [profile(v[5]) for v in stats.values()]
    totals = [v[5].total() for v in stats.values()]
    freq = []
    for k, (name, counts) in enumerate(stats.items()):
        after = Counter({w[-1]: n for w, n in counts[1].items() if w[0] == "o"})
        print(
            name,
            "qo types",
            len(after),
            "unmet",
            sum(n for _, n in after.most_common()[17:]),
            "six sites",
            totals[k],
            "unmet capacity",
            totals[k] - unrestricted(demands[k]),
        )
        for w, n in after.most_common():
            freq.append(dict(sample=name, unit=w, count=n))
    save(out / "after_o.tsv", freq)
    records = []
    for lang in ("latin", "italian"):
        for book in sources.corpora.texts(lang):
            seq = np.array(fold(book, lang))
            if len(seq) < size:
                continue
            for mode, use in (("whole", seq), ("equal", seq[:size])):
                scores = best(build(use, 6), demands)
                for name, total, score, demand in zip(groups, totals, scores, demands):
                    records.append(
                        dict(
                            language=lang,
                            book=book.name,
                            mode=mode,
                            n=len(use),
                            sample=name,
                            sites=total,
                            bound=score,
                            missed=total - score,
                            beyond_capacity=unrestricted(demand) - score,
                        )
                    )
    save(out / "nested.tsv", records)
    for mode in ("whole", "equal"):
        for name in groups:
            hits = [r for r in records if r["sample"] == name and r["mode"] == mode]
            win = min(hits, key=lambda r: r["missed"])
            print(mode, name, win["book"], win["missed"], "minimum beyond capacity", win["beyond_capacity"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=ROOT)
    run(parser.parse_args().out)
