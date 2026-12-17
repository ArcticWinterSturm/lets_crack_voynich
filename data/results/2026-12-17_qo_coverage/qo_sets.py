"""Enumerate every common 17-unit set containing qo and certify the best physical scores."""

from itertools import combinations
from functools import lru_cache
import numpy as np
from qo_paths import ROOT, Path, UNITS, raw, options, match, ALL, save, intervals, argparse
from writer17 import collision

SETS = [
    tuple(w for w in UNITS if w not in omit) for omit in combinations([u for u in UNITS if u != "qo"], len(UNITS) - 17)
]
LIMIT = (1 << len(SETS)) - 1
MASK = {w: sum(1 << j for j, s in enumerate(SETS) if w in s) for w in UNITS}


def analyze(text):
    # Bits for at least one path and for more than one path.
    @lru_cache(None)
    def visit(i):
        if i == len(text):
            return LIMIT, 0
        anyway = multiple = 0
        for w in UNITS:
            if text.startswith(w, i):
                can, more = visit(i + len(w))
                can &= MASK[w]
                multiple |= (more & MASK[w]) | (anyway & can)
                anyway |= can
        return anyway, multiple

    return visit(0)


def direct(text, pool):
    count = [1] + [0] * len(text)
    for i in range(len(text)):
        for w in pool:
            if text.startswith(w, i):
                count[i + len(w)] += count[i]
    return count[-1]


def array(bits):
    return np.unpackbits(
        np.frombuffer(bits.to_bytes((len(SETS) + 7) // 8, "little"), dtype=np.uint8), bitorder="little"
    )[: len(SETS)].astype(np.int32)


@lru_cache(None)
def table(index):
    pool = SETS[index]
    rows = {}
    for s in sorted(ALL):
        row = [[el for el in cell if raw(el[2]) in pool] for cell in options(31, s)]
        result = match(row, ALL)
        if not result:
            return {}
        assert {raw(el[2]) for el in result.values()} == set(pool)
        rows[s] = result
    return rows


def run(out):
    data = intervals("zl")
    alt = {r["interval"]: int(r["sites"]) for r in intervals("agreement")}
    metrics = {}
    targets = LIMIT
    trials = 0
    rng = np.random.default_rng(565)
    for r in data:
        text = r["interval"]
        can, more = analyze(text)
        one = can ^ more
        if int(r["target"]):
            targets &= one
        for i in rng.integers(0, len(SETS), 3):
            i = int(i)
            n = direct(text, SETS[i])
            assert bool(can & (1 << i)) == (n > 0) and bool(one & (1 << i)) == (n == 1)
            trials += 1
        for mode, mask in (("read", can), ("unique", one)):
            v = array(mask)
            for name, n in (("zl", int(r["sites"])), ("agreement", alt.get(text, 0))):
                if not n:
                    continue
                for part in ["all"] + ([] if int(r["target"]) else ["other"]):
                    for suffix, weight in (("types", 1), ("sites", n)):
                        key = "_".join((name, part, mode, suffix))
                        metrics.setdefault(key, np.zeros(len(SETS), dtype=np.int32))[:] += v * weight
    both = MASK["ke"] & MASK["te"] & MASK["k"] & MASK["t"] & MASK["e"]
    assert not (targets & both)
    print(
        "sets",
        len(SETS),
        "six unique",
        targets.bit_count(),
        "both cuts and six unique",
        (targets & both).bit_count(),
        "literal checks",
        trials,
    )
    result = []
    keys = []
    saved = set()
    for name, value in metrics.items():
        order = np.argsort(-value, kind="stable")
        for idx in order:
            i = int(idx)
            if table(i):
                break
        else:
            raise AssertionError
        result.append(
            dict(
                metric=name,
                upper=int(value.max()),
                working=int(value[i]),
                id=i + 1,
                all_six=int(bool(targets & (1 << i))),
                collision=collision(SETS[i]),
                alphabet=" ".join(SETS[i]),
            )
        )
        if i not in saved:
            saved.add(i)
            for s, row in table(i).items():
                for k, (p, j, w) in sorted(row.items()):
                    keys.append(
                        dict(
                            id=i + 1, home=32, before=s + 1, input_index=k + 1, spoke=p + 1, written=raw(w), after=j + 1
                        )
                    )
        if name.startswith("zl"):
            print(name, int(value.max()), int(value[i]), i + 1, collision(SETS[i]), " ".join(SETS[i]))
    print("physically tested", table.cache_info().currsize, "certificates", len(saved))
    save(out / "maxima.tsv", result)
    save(out / "static_keys.tsv", keys)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out", type=Path, default=ROOT)
    run(p.parse_args().out)
