"""Refit the previous-unit cue with matched boundaries and an exact two-way split."""

import ctypes as ct
import sys
import subprocess, tempfile
from itertools import product
from selectors_test import (
    ROOT,
    Path,
    argparse,
    build,
    score,
    sites,
    books,
    runs,
    save,
    Counter,
    defaultdict,
    Random,
    np,
    median,
)
from counts import UNIT


def metadata(book):
    found = {}
    for group in runs(book):
        line = group[0]["locus"]
        seq = [(w, t["position"], u + 1) for t in group for u, w in enumerate(UNIT.findall(t["word"]))]
        for i, (w, pos, u) in enumerate(seq[:-2]):
            if w == "q" and seq[i + 1][0] == "o":
                before = seq[i - 1][0] if i > 0 else "-"
                found[f"{line}.{pos}/{u}"] = (before, u == 1, pos == seq[i + 1][1], pos == seq[i + 2][1])
    return found


def compile_lib(tmp):
    lib = Path(tmp) / "binary.so"
    subprocess.run(
        ["g++", "-O3", "-std=c++17", "-fPIC", "-shared", str(ROOT / "binary.cpp"), "-o", str(lib)], check=True
    )
    f = ct.CDLL(str(lib)).partition_cues
    arr = np.ctypeslib.ndpointer(np.int32, flags="C_CONTIGUOUS")
    f.argtypes = [ct.c_int, ct.c_int, arr, arr, ct.POINTER(ct.c_uint64)]
    f.restype = ct.c_int
    return f


def binary(f, prep, v, g):
    assert g <= 64 and len(prep) <= 4
    idx = prep[-1][2]
    a = []
    parent = []
    for p, r, d, ids, w in reversed(prep):
        assert len(p) <= 1 and len(d) <= 64
        a.append(np.bincount(v[ids] * 64 + w, minlength=g * 64).reshape(g, 64))
        parent.append(idx[p[0]] if p else -1)
    args = np.ascontiguousarray(np.stack(a, axis=1), dtype=np.int32)
    ptr = ct.c_uint64()
    best = f(g, len(prep), np.array(parent, dtype=np.int32), args, ct.byref(ptr))
    assignment = np.array([(ptr.value >> i) & 1 for i in range(g)])
    assert score(prep, assignment[v]) == best
    return best, assignment


def run(out, f, draws, sample, variant):
    rng = Random(571)
    detail = []
    groups = []
    summary = []
    for name, book in books():
        if name != sample:
            continue
        meta = metadata(book)
        data = list(sites(book))
        for page, loc, c, t in data:
            assert c["prev"] == meta[loc][0]
        print(name, Counter(meta[x[1]][1:] for x in data))
        for mode in ("boundaries", "next", "gap", "same"):
            if variant != mode:
                continue
            bag = defaultdict(list)
            rows = []
            for row in data:
                page, loc, c, t = row
                prev, initial, together, next_here = meta[loc]
                if mode in ("gap", "same") and (not initial or prev == "-" or not together):
                    continue
                if mode == "same" and not next_here:
                    continue
                tag = (page, prev == "-", initial, together)
                if mode == "next":
                    tag += (next_here,)
                bag[tag].append(len(rows))
                rows.append(row)
            keys = Counter(r[2]["prev"] for r in rows)
            labels = [k for k, _ in keys.most_common()]
            v = np.array([labels.index(r[2]["prev"]) for r in rows])
            prep = build([r[3] for r in rows])
            unsplit = score(prep, v * 0)
            for i, k in enumerate(labels):
                part = [r[3] for r in rows if r[2]["prev"] == k]
                active = [(p, len({t[len(p)] for t in part if len(t) > len(p) and t[: len(p)] == p})) for p, *_ in prep]
                groups.append(
                    dict(
                        sample=name,
                        mode=mode,
                        prev=k,
                        sites=len(part),
                        root=active[-1][1],
                        branches=" ".join(f"{p[0]}={n}" for p, n in active[:-1]),
                    )
                )
            # Validate the exact binary search on smaller merged label sets.
            z = v % 7
            assert binary(f, prep, z, 7)[0] == min(
                score(prep, np.array((0,) + tail)[z]) for tail in product(range(2), repeat=6)
            )
            scores = []
            for r in range(draws + 1):
                order = list(range(len(v)))
                if r:
                    for ids in bag.values():
                        for j, i in zip(ids, rng.sample(ids, len(ids))):
                            order[j] = i
                u = v[order]
                free = score(prep, u)
                two, a = binary(f, prep, u, len(labels))
                assert free <= two <= unsplit
                if r == 0:
                    selected = " ".join(k for k, b in zip(labels, a) if b)
                scores.append((free, two))
                detail.append(dict(sample=name, mode=mode, draw=r, free=free, two=two))
            result = dict(
                sample=name, mode=mode, n=len(rows), one=unsplit, free=scores[0][0], two=scores[0][1], second=selected
            )
            if draws:
                for j, word in enumerate(("free", "two")):
                    vals = [s[j] for s in scores[1:]]
                    result[word + "_median"] = median(vals)
                    result[word + "_as_good"] = sum(x <= scores[0][j] for x in vals)
            print(*result.values(), flush=True)
            summary.append(result)
    for key, rows in [("previous", summary), ("conditioned", detail), ("preceding", groups)]:
        save(out / f"{key}_{sample}_{variant}.tsv", rows)


def gather(out):
    import csv

    for key in ("previous", "conditioned", "preceding"):
        rows = []
        for sample in ("zl", "agreement"):
            for mode in ("boundaries", "next", "gap", "same"):
                with (out / f"{key}_{sample}_{mode}.tsv").open() as f:
                    rows.extend(csv.DictReader(f, delimiter="\t"))
        save(out / f"{key}.tsv", rows)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out", type=Path, default=ROOT)
    p.add_argument("--draws", type=int, default=999)
    p.add_argument("--sample", choices=("zl", "agreement"))
    p.add_argument("--variant", choices=("boundaries", "next", "gap", "same"))
    args = p.parse_args()
    if not args.sample and not args.variant:
        gather(args.out)
        sys.exit(0)
    if not args.sample or not args.variant:
        p.error("specify sample and variant together")
    with tempfile.TemporaryDirectory() as tmp:
        run(args.out, compile_lib(tmp), args.draws, args.sample, args.variant)
