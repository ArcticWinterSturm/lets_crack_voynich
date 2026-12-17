"""Refit exact subsets of active override letters in every control draw."""

from pathlib import Path
import argparse
import ctypes
import subprocess
import sys
import tempfile
import numpy as np

ROOT = Path(__file__).resolve().parent
OLD = ROOT.parent / "2026-12-17_inner_key"
sys.path.insert(0, str(OLD))
from inner_scores import weights, HOMES
from inner_keys import read, save, segment, LETTERS

POPCOUNT = np.array([i.bit_count() for i in range(1 << 17)], dtype=np.uint8)
COLUMNS = ("train", "held", "all", "agreement", "types", "design", "other_held", "unseen_held")
BUDGET = (0, 1, 2, 17)


def scorer():
    so = Path(tempfile.mkdtemp()) / "masks.so"
    subprocess.run(
        [
            "cc",
            "-Wall",
            "-Wextra",
            "-Werror",
            "-O3",
            "-std=c99",
            "-march=native",
            "-shared",
            "-fPIC",
            str(ROOT / "qo_masks.c"),
            "-o",
            str(so),
        ],
        check=True,
    )
    func = ctypes.CDLL(str(so)).scan
    byte = np.ctypeslib.ndpointer(np.uint8, flags="C_CONTIGUOUS")
    ints = np.ctypeslib.ndpointer(np.int32, flags="C_CONTIGUOUS")
    func.argtypes = [ctypes.c_int, ctypes.c_int, ints, byte, ints, byte, byte, ints]
    func.restype = None
    return func


def paths():
    names, values = weights(OLD)
    values[:, 6] = values[:, 1] * (values[:, 5] == 0)
    values[:, 7] = values[:, 1] * (values[:, 0] == 0)
    assert values[:, 0].sum() < 32768
    sets = []
    for r in sorted(read(OLD, "keys.tsv"), key=lambda row: row["units"].split()):
        if r["single"] != "1" or r["collision"] != "-":
            continue
        key = r["units"].split()
        off = [0]
        seq = []
        valid = []
        for i, text in enumerate(names):
            try:
                units = segment(key + ["qo"], text)
            except ValueError:
                continue
            seq.extend(key.index(w) for w in units[:-1])
            off.append(len(seq))
            valid.append(i)
        assert len(valid) <= 1600
        sets.append((int(r["id"]), np.array(off, dtype=np.int32), np.array(seq, dtype=np.uint8), values[valid]))
    assert len(sets) == 6
    return sets


def run(out, shard):
    score = scorer()
    settings = paths()
    rng = np.random.default_rng(567)
    perms = np.array([np.arange(17)] + [rng.permutation(17) for _ in range(999)], dtype=np.uint8)
    data = []
    for trial in range(100 * shard, 100 * shard + 100):
        p = perms[trial]
        winners = {}
        for idx, (key, off, seq, values) in enumerate(settings):
            for h in HOMES:
                scores = np.zeros((4, len(COLUMNS) + 2), dtype=np.int32)
                score(len(values), h % 17, off, seq, values, p, POPCOUNT, scores)
                assert np.all(scores[:, 2] >= 0)
                for k, row in enumerate(scores):
                    mask, conflict, *v = map(int, row)
                    for family in (("original", "odd") if h == 18 else ("odd",)):
                        t = (family, BUDGET[k])
                        rank = (-v[0], mask.bit_count(), idx, h, mask)
                        if t not in winners or rank < winners[t][0]:
                            winners[t] = rank, dict(
                                trial=trial,
                                family=family,
                                budget=BUDGET[k],
                                id=key,
                                home=h + 1,
                                off=mask,
                                size=mask.bit_count(),
                                conflicts=conflict,
                                **dict(zip(COLUMNS, v)),
                            )
        data.extend(winners[t][1] for t in sorted(winners))
        if trial % 20 == 0:
            print("done", trial, flush=True)
    save(out / f"switch{shard}.tsv", data)


def gather(out):
    data = [r for i in range(10) for r in read(out, f"switch{i}.tsv")]
    assert len(data) == 8000
    base = {
        (r["selection"], r["trial"]): r
        for r in read(OLD, "draws.tsv")
        if r["family"] == "single" and r["select"] == "train"
    }
    for r in data:
        if r["budget"] == "0":
            assert all(
                r[k] == base[r["family"], r["trial"]][k]
                for k in ("id", "home", "train", "held", "all", "types", "agreement")
            )
    save(out / "switches.tsv", data)
    summary = []
    for family in ("original", "odd"):
        baseline = np.array([int(r["held"]) for r in data if r["family"] == family and r["budget"] == "0"])
        for budget in BUDGET:
            rows = [r for r in data if r["family"] == family and int(r["budget"]) == budget]
            assert len(rows) == 1000 and rows[0]["trial"] == "0"
            actual = rows[0]
            vals = np.array([int(r["held"]) for r in rows])
            delta = vals - baseline
            summary.append(
                dict(
                    **actual,
                    median=np.median(vals[1:]),
                    ge=int((vals[1:] >= vals[0]).sum()),
                    change=delta[0],
                    median_change=np.median(delta[1:]),
                    ge_change=int((delta[1:] >= delta[0]).sum()),
                )
            )
            print(
                family,
                budget,
                actual["id"],
                actual["home"],
                actual["size"],
                vals[0],
                summary[-1]["ge"],
                delta[0],
                summary[-1]["ge_change"],
            )
    save(out / "switch_summary.tsv", summary)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out", type=Path, default=ROOT)
    p.add_argument("--shard", type=int, choices=range(10))
    args = p.parse_args()
    if args.shard is None:
        gather(args.out)
    else:
        run(args.out, args.shard)
