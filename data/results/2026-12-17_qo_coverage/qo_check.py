"""Audit the fixed alphabet, its better-scoring rivals and missing spellings."""

from collections import Counter
import re
import random
import numpy as np
from qo_sets import SETS, analyze, array, direct, table
from qo_paths import ROOT, Path, ALL, LETTERS, raw, options, match, cuts, read, save, intervals, UNITS, argparse
from writer17 import segment

NAMES = ("an", "ar", "p", "bench", "letters")


def expansions(out):
    rows = intervals("zl")
    length = max(len(m) for r in rows for m in re.findall("i+", r["interval"]))
    extra = [["a" + "i" * n + last for n in range(1, length + 1)] for last in ("n", "r")] + [
        ["p"],
        ["c" + x + "h" for x in "ktpf"],
        ["i", "n"],
    ]
    pools = {s: set(UNITS).union(*(extra[i] for i in range(5) if (s >> i) & 1)) for s in range(32)}

    def label(s):
        return "+".join(NAMES[i] for i in range(5) if (s >> i) & 1) or "base"

    details = []
    summary = []
    for name in ("zl", "agreement"):
        counts = Counter()
        for row in intervals(name):
            text = row["interval"]
            if direct(text, UNITS):
                continue
            passed = [s for s, pool in pools.items() if direct(text, pool)]
            minimal = [s for s in passed if not any(t != s and t & s == t for t in passed)]
            for s in passed:
                counts[s] += int(row["sites"])
            details.append(
                dict(sample=name, interval=text, sites=row["sites"], minimal=" OR ".join(map(label, minimal)) or "none")
            )
        failed = sum(int(r["sites"]) for r in details if r["sample"] == name)
        for mask in range(32):
            summary.append(
                dict(
                    sample=name,
                    expansion=label(mask),
                    failed=failed,
                    recovered=counts[mask],
                    remaining=failed - counts[mask],
                )
            )
        print(
            name,
            "failed",
            failed,
            "single additions",
            [counts[1 << i] for i in range(5)],
            "first four",
            counts[15],
            "all",
            counts[31],
        )
    save(out / "expansions.tsv", summary)
    save(out / "failures.tsv", details)


def hall(i):
    # A set of inputs with too few neighbours certifies impossibility
    # without trusting the matching code used to identify the winner.
    pool = SETS[i]
    for s in sorted(ALL):
        row = [[el for el in cell if raw(el[2]) in pool] for cell in options(31, s)]
        if match(row, ALL):
            continue
        neighbour = [sum(1 << pool.index(w) for w in set(raw(el[2]) for el in cell)) for cell in row]
        available = [0] * (1 << 17)
        for bits in range(1, 1 << 17):
            low = bits & -bits
            union = available[bits ^ low] | neighbour[low.bit_length() - 1]
            available[bits] = union
            if union.bit_count() < bits.bit_count():
                inputs = [k for k in range(17) if bits & (1 << k)]
                choices = {
                    raw(w)
                    for k in inputs
                    for p in range(k, 68, 17)
                    for r in (1, 3, 4)
                    for w in cuts((s + p - 31) % 68 if r == 1 else p, r)
                } & set(pool)
                assert len(choices) == union.bit_count() < len(inputs)
                return dict(
                    id=i + 1,
                    alphabet=" ".join(pool),
                    state=s + 1,
                    inputs="".join(LETTERS[k] for k in inputs),
                    choices=" ".join(sorted(choices)) or "-",
                )
    raise AssertionError("A rival is feasible")


def audit(out):
    cert = read(out, "static_keys.tsv")
    pool = SETS[9810]
    byout = {s: {} for s in ALL}
    for r in cert:
        assert int(r["id"]) == 9811 and int(r["home"]) == 32
        s, k, p, j = [int(r[f]) - 1 for f in ("before", "input_index", "spoke", "after")]
        w = r["written"]
        assert p % 17 == k and (s + p - 31) % 68 == j and w in [raw(x) for x in cuts(j, 1) + cuts(p, 3) + cuts(p, 4)]
        byout[s][w] = (k, p, j)
    assert all(set(row) == set(pool) and len({k for k, p, j in row.values()}) == 17 for row in byout.values())

    def replay(s, seq, record=False):
        result = []
        for w in seq:
            k, p, j = byout[s][w]
            if record:
                result.append(dict(before=s + 1, letter=LETTERS[k], spoke=p + 1, written=w, after=j + 1))
            s = j
        return s, result

    rivals = set()
    trials = 0
    for name in ("zl", "agreement"):
        totals = {}
        for r in intervals(name):
            text = r["interval"]
            can, many = analyze(text)
            for mode, mask in (("read", can), ("unique", can ^ many)):
                score = array(mask)
                for part in ["all"] + ([] if int(r["target"]) else ["other"]):
                    for suffix, n in (("types", 1), ("sites", int(r["sites"]))):
                        key = "_".join((name, part, mode, suffix))
                        totals.setdefault(key, np.zeros(len(SETS), dtype=np.int32))[:] += score * n
            if name == "zl":
                n = direct(text, pool)
                assert n == int(bool(can & (1 << 9810))) and n <= 1
                try:
                    seq = segment(pool, text)
                except ValueError:
                    assert not n
                    continue
                assert n and "".join(seq) == text
                for s in ALL:
                    assert replay(s, seq)[0] == 52
                    trials += 1
        for r in read(out, "maxima.tsv"):
            if not r["metric"].startswith(name + "_"):
                continue
            values = totals[r["metric"]]
            assert values[9810] == int(r["working"]) and values.max() == int(r["upper"])
            rivals.update(int(i) for i in np.flatnonzero(values > values[9810]))
    save(out / "obstructions.tsv", [hall(i) for i in sorted(rivals)])
    save(out / "kchyqo.tsv", replay(52, segment(pool, "kchyqo"), True)[1])
    rng = random.Random(565)
    for _ in range(1000):
        seq = rng.choices(pool, k=100)
        assert segment(pool, "".join(seq)) == seq
        replay(rng.randrange(68), seq)
    print("full replays", trials, "higher-scoring sets refuted", len(rivals), "random sequences", 1000)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out", type=Path, default=ROOT)
    args = p.parse_args()
    audit(args.out)
    expansions(args.out)
