"""Reconstruct the archived permutations, score each distinct q window, then restore multiplicity."""

import ctypes as ct
from pathlib import Path
import re
import sys
import numpy as np
from verify529 import table
from words import BENCH, NAMES, NNULL, save, segments

SOURCE = Path(__file__).resolve().parent.parent / "2026-12-15_g9control"
ORDERS = ("1234", "1243", "1324", "1342", "1423", "1432")
FIND = re.compile(r"(?=(q[a-z]{6}))")


def windows(root, number, panel):
    docs = [line for odd, line in segments(root, NAMES[number]) if panel == "all" or odd]
    words = [w for line in docs for w in line]
    lines = np.repeat(np.arange(len(docs)), list(map(len, docs)))
    starts = np.flatnonzero(np.diff(lines)) + 1
    rng = np.random.default_rng(952900 + number * 2 + int(panel == "odd"))
    for rep in range(NNULL + 1):
        order = np.lexsort((rng.random(len(words)), lines)) if rep else range(len(words))
        parts = [words[i] for i in order]
        for j in starts:
            parts[j] = "|" + parts[j]
        yield FIND.findall("".join(parts))


def score(root, types):
    lib = ct.CDLL(str(root / "orders.so"))
    lib.prepare.argtypes = [ct.c_char_p]
    lib.prepare.restype = ct.c_int
    lib.assess.argtypes = [ct.c_char_p, ct.c_char_p, ct.c_int, ct.c_void_p]
    lib.assess.restype = None
    assert lib.prepare(str(root / "edges").encode()) == 16258
    block = "".join(types).encode("ascii")
    n = len(types)
    assert len(block) == n * 7
    values = np.empty((6, n), dtype=np.uint8)
    for k, o in enumerate(ORDERS):
        lib.assess(o.encode(), block, n, values[k].ctypes.data)
        assert np.array_equal(values[k] > 0, values[0] > 0)
        if 2 <= k <= 4:
            assert np.array_equal(values[k], values[1])
        print(o, "checked", n, flush=True)
    return np.column_stack((values[0] > 0, (values == 2).T))


def main(root):
    ref = {
        (r["name"], r["panel"], int(r["rep"])): r
        for p in ("observed", "nulls")
        for r in table(SOURCE / (p + ".tsv"))
    }
    idx = {}
    cases = {}
    for number, name in enumerate(NAMES):
        for panel in ("all", "odd"):
            for rep, ws in enumerate(windows(root, number, panel)):
                key = name, panel, rep
                assert len(ws) == int(ref[key]["q"])
                cases[key] = np.fromiter((idx.setdefault(w, len(idx)) for w in ws), dtype=np.int32)
    assert cases.keys() == ref.keys()
    hits = score(root, idx)
    counts = []
    bench = []
    actual = {}
    for key, ids in cases.items():
        name, panel, rep = key
        r = ref[key]
        rows = hits[ids]
        total = rows.sum(axis=0)
        assert tuple(total[:2]) == (int(r["base"]), int(r["cycle"]))
        counts.append(
            dict(
                name=name,
                panel=panel,
                rep=rep,
                q=len(ids),
                free=total[0],
                **dict(zip(ORDERS, total[1:])),
                only1234=int(sum(rows[:, 1] & ~rows[:, 2])),
                only1243=int(sum(rows[:, 2] & ~rows[:, 1])),
            )
        )
        if not rep:
            if name == "real":
                actual[panel] = np.bincount(ids, minlength=len(idx))
            words = [w for odd, line in segments(root, name) if odd or panel == "all" for w in line]
            b = dict(
                bench_words=sum(any(x in w for x in BENCH) for w in words),
                **{x: sum(w.count(x) for w in words) for x in BENCH},
            )
            assert all(int(r[k]) == v for k, v in b.items())
            bench.append(dict(name=name, panel=panel, tokens=len(words), **b))
    save(root / "counts.tsv", counts)
    save(root / "benches.tsv", bench)
    save(
        root / "manuscript.tsv",
        [
            dict(
                window=w,
                all=actual["all"][i],
                odd=actual["odd"][i],
                free=int(hits[i, 0]),
                **dict(zip(ORDERS, map(int, hits[i, 1:]))),
            )
            for w, i in sorted(idx.items())
            if actual["all"][i]
        ],
    )
    print("Matched all", len(counts), "I529 triples and", len(bench), "bench inventories")
    print("Four conjugate cycles agree on every distinct window")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
