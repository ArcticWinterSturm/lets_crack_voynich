"""Find settings for complete runs and the minimum number of arbitrary restarts."""

from pathlib import Path
import argparse
from collections import defaultdict
from check import EXAMPLES
from dial import Reader, ALL, N, rotate, places, corpus, runs, save
from stream import PathReader


def prefixes(m, words, moving):
    pool = {}
    for i, w in enumerate(words):
        nxt = {}
        for j, diff in m.states(w):
            if not i:
                # Any first state is allowed. Only a sole choice of p
                # can exclude a home by forcing zero displacement.
                mask = ALL ^ rotate(diff, j) if moving and diff.bit_count() == 1 else ALL
            else:
                mask = 0
                for prev, homes in pool.items():
                    if not moving or j != prev:
                        mask |= homes & rotate(diff, prev)
            if mask:
                nxt[j] = mask
        pool = nxt
        result = 0
        for v in pool.values():
            result |= v
        yield result


def analyze(m, words, moving):
    n = len(words)
    cost = [0] + [n + 1] * n
    for start in range(n):
        for end, mask in enumerate(prefixes(m, words[start:], moving), start + 1):
            if start == 0 and end == n:
                whole = mask
            if mask:
                cost[end] = min(cost[end], cost[start] + 1)
            if not moving and end - start == 3:
                assert mask == m.triple(*words[start:end])
    assert 1 <= cost[n] <= n and bool(whole) == (cost[n] == 1)
    return whole, cost[n] - 1


def single(m):
    # Independently exhibit a one-sided contact for each single fragment.
    direct = set()
    for lookup, selected in ((m.head, m.outer), (m.tail, not m.outer)):
        for (w, omit), mask in lookup.items():
            pos = (mask & -mask).bit_length() - 1
            h, s = 31, 11
            p = pos if selected else (pos + h - s) % N
            j = (s + p - h) % N
            assert any(a >> p & 1 and b >> j & 1 for a, b in m.cuts(w, True))
            direct.add(w)
    assert direct == m.single
    assert all(w in direct or any(w[:i] in direct and w[i:] in direct for i in range(1, len(w))) for w in m.options)
    return len(direct), len(m.options)


def main(root):
    blocks = [b for b in runs(corpus("zl"), Reader(), corpus("it")) if len(b) >= 3]
    assert sum(len(b) - 2 for b in blocks) == 2776
    rows = []
    stats = defaultdict(list)
    for outer in (True, False):
        m = PathReader(outer, "silent")
        tag = "outer" if outer else "inner"
        print(tag, "one-sided and all stroke strings", single(m))
        for moving in (False, True):
            for block in blocks:
                words = [r["word"] for r in block]
                mask, cost = analyze(m, words, moving)
                stats[tag, int(moving), len(words)].append(cost)
                stats[tag, int(moving), 0].append(cost)
                rows.append(
                    dict(
                        returns=tag,
                        moving=int(moving),
                        locus=block[0]["locus"],
                        position=block[0]["position"],
                        length=len(words),
                        words=" ".join(words),
                        homes=places(mask),
                        breaks=cost,
                    )
                )
            for label, seq in EXAMPLES.items():
                mask, cost = analyze(m, seq.split(), moving)
                print(tag, int(moving), label, places(mask), "breaks", cost)
    summary = []
    for (tag, moving, n), v in sorted(stats.items()):
        row = dict(
            returns=tag,
            moving=moving,
            length=n or "all",
            runs=len(v),
            failed=len(v) - v.count(0),
            breaks=sum(v),
            most=max(v),
        )
        summary.append(row)
        if not n:
            print(row)
    for moving in (0, 1):
        a, b = ([r for r in rows if r["returns"] == tag and r["moving"] == moving] for tag in ("inner", "outer"))
        assert len(a) == len(b) == 1529
        for n in (3, 4, 5, 6, 7, 8):
            panel = []
            for x, y in zip(a, b):
                assert (x["locus"], x["position"], x["words"]) == (y["locus"], y["position"], y["words"])
                if x["length"] >= n:
                    panel.append(min(x["breaks"], y["breaks"]))
            print(
                "moving",
                moving,
                "length >=",
                n,
                "both fail",
                len(panel) - panel.count(0),
                "of",
                len(panel),
                "breaks",
                sum(panel),
            )
    save(root / "chains.tsv", rows)
    save(root / "chain_counts.tsv", summary)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    main(parser.parse_args().out)
