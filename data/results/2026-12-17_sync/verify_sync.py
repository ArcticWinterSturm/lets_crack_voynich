"""Verify inverse transitions, one-unit deletions and positive and negative controls."""

from itertools import product
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import maximum_bipartite_matching
from collections import Counter
import csv
from readers import ROOT, Path, POS, np, reader, alphabets, board, read, save, steps, HOMES, SIGNS, argparse
from recovery import panel, prepare, follow, record, errors
from sync_joint import table


def independent(abc, desired):
    # A proposed reset occupies exactly one spoke for a given offset.
    for offset in range(68):
        fixed = {(j - offset) % 68: w for w, j in desired.items()}
        if len(fixed) != len(desired) or len({p % 17 for p in fixed}) != len(fixed):
            return False
        mat = np.zeros((17, 17), dtype=np.int8)
        for k, edges in enumerate(board(offset, abc)):
            for p, j, w in edges:
                if w not in desired or fixed.get(p) == w:
                    mat[k, abc.index(w)] = 1
        if min(maximum_bipartite_matching(csr_matrix(mat))) < 0:
            return False
    return True


def check_tables(out):
    for mode, abc in alphabets():
        targets = {
            r["sign"]: tuple(int(x) - 1 for x in r["full"].split())
            for r in read(out, "possible.tsv")
            if r["mode"] == mode and r["full"] != "-"
        }
        # Exhaust the next larger sets and verify every reported maximum.
        solutions = [r for r in read(out, "largest.tsv") if r["mode"] == mode]
        expected = {r["targets"] for r in solutions}
        got = set()
        mx = len(next(iter(expected)).split())
        for entry in product(*[t if w == "q" else (None,) + t for w, t in targets.items()]):
            d = {w: j for w, j in zip(targets, entry) if j is not None}
            if len(d) >= mx and independent(abc, d):
                got.add(" ".join(f"{w}={j+1}" for w, j in d.items()))
        assert got == expected
        print(mode, "independent maxima", len(got), mx)
    assert mode == "left_p"
    fwd = read(out, "example_key.tsv")
    fixed = {
        w: next(iter(dests)) - 1 for w in abc if len(dests := {int(t["after"]) for t in fwd if t["unit"] == w}) == 1
    }
    jump, plain, forward = table(abc, 18, fixed)
    assert all({k: str(v) for k, v in a.items()} == b for a, b in zip(forward, fwd, strict=True))
    print("actual resets", fixed.keys())
    return abc, jump


def run(out):
    abc, constructed = check_tables(out)
    data = prepare(abc, panel())
    rows = []
    for mode, maps in [
        ("constructed", constructed),
        ("permutation", np.array([(POS + i + 1) % 68 for i in range(17)])),
        *[(f"frozen{h+1}", reader(abc, h)[0]) for h in HOMES],
    ]:
        err = errors(maps)
        cache = {}
        for scope in ("paragraph", "line"):
            samples = [r for r in data if r["scope"] == scope]
            stats = [record(r, maps, err, cache) for r in samples]
            for i, r in enumerate(samples):
                if i % 29:
                    continue
                seq = r["first"]
                # Direct paired runs instead of pulling back an end-state vector.
                changed = after = full = 0
                for s in range(68):
                    for lost in range(17):
                        a, b = maps[lost, s], s
                        if a == b:
                            continue
                        changed += 1
                        for j, k in enumerate(seq):
                            a, b = maps[k, a], maps[k, b]
                            if not j:
                                after += int(a == b)
                        full += int(a == b)
                v = stats[i]
                assert (changed, after, full) == (v["changed"], v["repaired_sign"], v["repaired_word"])
            row = dict(
                mode=mode,
                scope=scope,
                words=len(stats),
                at_sign=sum(x["after_sign"] == 1 for x in stats),
                at_word=sum(x["after_word"] == 1 for x in stats),
                changed=sum(x["changed"] for x in stats),
                repair_sign=sum(x["repaired_sign"] for x in stats),
                repair_word=sum(x["repaired_word"] for x in stats),
            )
            if mode == "permutation":
                assert row["at_word"] == row["repair_word"] == 0
            print(*row.values())
            rows.append(row)
    save(out / "controls.tsv", rows)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out", type=Path, default=ROOT)
    run(p.parse_args().out)
