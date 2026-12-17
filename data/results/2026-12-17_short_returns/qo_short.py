"""Sharp pooled first-return bounds over all assignments of seventeen letters."""

import argparse
from collections import Counter
from functools import lru_cache
from itertools import permutations
from pathlib import Path
import re
import sys
import numpy as np

ROOT = Path(__file__).resolve().parent
OLD = ROOT.parent / "2026-12-17_qo_coverage"
sys.path.insert(0, str(OLD))
from qo_paths import read, save, intervals, LETTERS
from reset_pairs import fold, sources, OLD as I563
from repeats import samples
from writer17 import segment

K = len(LETTERS)
POOL = tuple(read(OLD, "maxima.tsv")[0]["alphabet"].split())


def manuscript(out, groups):
    summary = []
    for name, runs in groups.items():
        stats = {k: Counter() for k in ("set", "adjacent", "room")}
        freqs = Counter()
        for seq in runs:
            text = "".join(seq)
            marks = [m.end() for m in re.finditer("qo", text)]
            for j, start in enumerate(marks):
                end = marks[j + 1] if j + 1 < len(marks) else None
                if end is None and start + 6 > len(text):
                    continue
                n = None
                small = False
                if end is not None:
                    gap = text[start:end]
                    freqs[gap] += 1
                    small = len(gap) <= 6
                    try:
                        n = len(segment(POOL, gap))
                    except ValueError:
                        pass
                for label in stats:
                    if label == "set" and n is None:
                        continue
                    if label == "adjacent" and end is None:
                        continue
                    if label == "room" and start + 6 > len(text):
                        continue
                    t = stats[label]
                    t["anchors"] += 1
                    t["one"] += int(n == 1)
                    t["two"] += int(n == 2)
                    t["unreadable_short"] += int(n is None and small)
                    t["extreme"] += int(small)
        assert freqs == Counter({r["interval"]: int(r["sites"]) for r in intervals(name)})
        for label, t in stats.items():
            n = t["anchors"]
            short = t["one"] + t["two"]
            upper = short + t["unreadable_short"]
            summary.append(
                dict(sample=name, selection=label, **t, short=short, upper=upper, rate=short / n, upper_rate=upper / n)
            )
            print(name, label, n, "one/two", t["one"], t["two"], "with unknown", upper, "extreme", t["extreme"])
    save(out / "manuscript.tsv", summary)


def optimize(seq, k=K):
    seq = np.asarray(seq, dtype=np.int64)  # 17 squared exceeds the byte range.
    assert k % 2
    c = np.bincount(seq[:-1] * k + seq[1:], minlength=k * k).reshape(k, k)
    first = c.sum(axis=1).tolist()
    pair = (c + c.T).tolist()

    @lru_cache(None)
    def min_pair(bits):
        if not bits:
            return 0, ()
        i = (bits & -bits).bit_length() - 1
        tail = bits ^ (1 << i)
        best = None
        remaining = tail
        while remaining:
            bit = remaining & -remaining
            remaining ^= bit
            j = bit.bit_length() - 1
            rest, chosen = min_pair(tail ^ bit)
            opt = (pair[i][j] + rest, ((i, j),) + chosen)
            if best is None or opt < best:
                best = opt
        return best

    choices = []
    for z in range(k):
        opposite, pairs = min_pair(((1 << k) - 1) ^ (1 << z))
        choices.append((first[z] + opposite, z, opposite, pairs))
    total, z, two, pairs = min(choices)
    weights = np.zeros(k, dtype=np.int64)
    for x, (i, j) in enumerate(pairs, 1):
        weights[i] = x
        weights[j] = k - x
    assert sorted(weights) == list(range(k))
    return (
        dict(total=total, zero=z, one=first[z], two=two, min_one=min(first), min_two=min(x[2] for x in choices)),
        weights,
    )


def events(seq, weights):
    values = weights[seq]
    return (values[:-1] == 0) | ((values[:-1] + values[1:]) % len(weights) == 0)


def phase(seq, weights):
    # The first character produced the candidate anchor. Only subsequent
    # characters count toward the one- and two-letter return horizon.
    s = np.cumsum(weights[seq]) % len(weights)
    hits = (s[:-2] == s[1:-1]) | (s[:-2] == s[2:])
    assert np.array_equal(hits, events(seq[1:], weights))
    # Also include the virtual pre-text position, to give all n-1 windows.
    residue = np.r_[0, s[:-2]]
    flags = np.r_[events(seq[:2], weights), hits]
    assert len(flags) == len(seq) - 1
    return np.bincount(residue, minlength=len(weights)), np.bincount(residue[flags], minlength=len(weights))


def blocks(seq, weights, lengths):
    assert sum(lengths) == len(seq)
    pos = 0
    anchors = misses = zero = none = 0
    for length in lengths:
        part = seq[pos : pos + length]
        pos += length
        if length < 3:
            continue
        s = np.cumsum(weights[part]) % K
        a = np.bincount(s[:-2], minlength=K)
        short = (s[:-2] == s[1:-1]) | (s[:-2] == s[2:])
        b = np.bincount(s[:-2][short], minlength=K)
        m = b.min()
        eligible = int(a[b == m].max())
        anchors += eligible
        misses += int(m)
        if m == 0:
            zero += eligible
        else:
            none += 1
    return dict(block_min=misses, block_anchors=anchors, free_block_capacity=zero, unavoidable_blocks=none)


def check():
    rng = np.random.default_rng(566)
    for k in (3, 5, 7):
        perms = np.array(list(permutations(range(k))))
        for j in range(20):
            seq = rng.integers(0, k, size=55)
            r, w = optimize(seq, k)
            v = perms[:, seq]
            short = (v[:, :-1] == 0) | ((v[:, :-1] + v[:, 1:]) % k == 0)
            assert short.sum(axis=1).min() == r["total"] == events(seq, w).sum()
            a, b = phase(seq, w)
            for x in range(k):
                s = (np.r_[0, np.cumsum(w[seq])] - x) % k
                assert (s[:-2] == 0).sum() == a[x]
                assert ((s[:-2] == 0) & ((s[1:-1] == 0) | (s[2:] == 0))).sum() == b[x]
    rows = read(OLD, "static_keys.tsv")
    assert len(rows) == 68 * 17
    for r in rows:
        s, k, j = map(int, (r["before"], r["input_index"], r["after"]))
        assert (s + k - 32 - j) % 17 == 0
        assert ((s + k - 32 - 53) % 17 == 0) == (r["written"] == "qo")
    print("60 exhaustive small instances and", len(rows), "physical transitions verified")


def run(out):
    check()
    groups = samples()
    manuscript(out, groups)
    lengths = list(map(len, groups["zl"]))
    results = []
    byphase = []
    blockdata = []
    for row in read(I563, "ranges.tsv"):
        if row["sample"] != "zl":
            continue
        name = row["book"]
        lang = name.split("_")[0]
        book = next(b for b in sources.corpora.texts(lang) if b.name == name)
        text = np.array(fold(book, lang))
        for mode, seq in (("whole", text), ("equal", text[: sum(lengths)])):
            opt, w = optimize(seq)
            a, b = phase(seq, w)
            assert a.sum() == len(seq) - 1 and b.sum() == opt["total"]
            rate = b / a
            assert np.all(a > 0)
            z = opt.pop("zero")
            results.append(
                dict(
                    book=name,
                    mode=mode,
                    windows=len(seq) - 1,
                    **opt,
                    rate=opt["total"] / (len(seq) - 1),
                    low=rate.min(),
                    high=rate.max(),
                    zero=LETTERS[z],
                    order="".join(LETTERS[j] for j in np.argsort(w)),
                )
            )
            for residue in range(K):
                byphase.append(
                    dict(
                        book=name,
                        mode=mode,
                        start=(53 - residue - 1) % 17 + 1,
                        anchors=int(a[residue]),
                        short=int(b[residue]),
                    )
                )
            if mode == "equal":
                blockdata.append(dict(book=name, **blocks(seq, w, lengths)))
    save(out / "optima.tsv", results)
    save(out / "phases.tsv", byphase)
    save(out / "blocks.tsv", blockdata)
    for mode in ("whole", "equal"):
        subset = [r for r in results if r["mode"] == mode]
        print(
            mode,
            "lowest pooled",
            min((r["rate"], r["book"]) for r in subset),
            "lowest tested phase",
            min((r["low"], r["book"]) for r in subset),
        )
    print(
        "block misses",
        min(r["block_min"] for r in blockdata),
        max(r["block_min"] for r in blockdata),
        "zero-short block capacity",
        min(r["free_block_capacity"] for r in blockdata),
        max(r["free_block_capacity"] for r in blockdata),
    )


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out", type=Path, default=ROOT)
    run(p.parse_args().out)
