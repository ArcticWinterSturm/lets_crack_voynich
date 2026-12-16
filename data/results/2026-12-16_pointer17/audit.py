"""Post hoc page ranks, independent margin controls and witness verification."""
import csv
import sys
from pathlib import Path

import numpy as np
from gaps import Q, extract, matrix, row_places, save
from linear import eliminate


def rank(rows):
    """Independent modular row-space basis using Python lists."""
    basis = {}
    for original in rows:
        a = [int(x) % Q for x in original]
        for j in sorted(basis):
            if a[j]:
                a = [(x-a[j]*y) % Q for x, y in zip(a, basis[j], strict=True)]
        if any(a):
            k = next(i for i, x in enumerate(a) if x)
            inv = pow(a[k], -1, Q)
            basis[k] = [x*inv % Q for x in a]
    return len(basis)


def read(name):
    with (Path(__file__).parent/(name+".tsv")).open() as stream:
        return list(csv.DictReader(stream, delimiter="\t"))


def values(s):
    return {k: int(v) for k, v in (pair.split("=") for pair in s.split())}


def verify():
    for item in read("summary"):
        rows = read(item["system"])
        names = list(rows[0])[2:]
        a = [[int(r[u]) for u in names] for r in rows]
        ab = [r+[int(row["change"])] for r, row in zip(a, rows, strict=True)]
        assert rank(a) == int(item["rank"])
        assert rank(ab) == rank(a)+int(item["events"] != "0")
    for item in read("contradictions"):
        rows = read(item["system"])
        weights = values(item["multipliers"])
        for name in list(rows[0])[1:]:
            v = sum(int(r[name])*weights.get(r["gap"], 0) for r in rows) % Q
            assert v == (int(item["residue"]) if name == "change" else 0)
        assert int(item["residue"]) != 0
    for item in read("witnesses"):
        moves, edits = values(item["steps"]), values(item["edits"])
        for r in read(item["system"]):
            pg, bounds = r["gap"].split("/")
            start, end = bounds.split("-")
            edit = edits.get(r["gap"], 0)+edits.get(pg+"/mark"+end, 0)-edits.get(pg+"/mark"+start, 0)
            assert (sum(moves[k]*int(r[k]) for k in moves)+edit-int(r["change"])) % Q == 0
    print("All ranks, contradictions and fitted witnesses verified from archived tables.")


def margins(gaps, rng):
    pos = row_places()
    anchors = {}
    edges = []
    for g in gaps:
        for i, w in [(g.left, g.start), (g.right, g.end)]:
            anchors[g.page, i] = pos[w]
        edges.append(((g.page, g.left), (g.page, g.right)))
    order = list(anchors)
    observed = np.array(list(anchors.values()))
    random = rng.integers(0, Q, (1000, len(order)))
    perm = np.tile(observed, (1000, 1))
    for page in sorted({p for p, _ in order}):
        js = [j for j, (pg, _) in enumerate(order) if pg == page]
        perm[:, js] = rng.permuted(perm[:, js], axis=1)
    return [np.array([arr[:, order.index(b)]-arr[:, order.index(a)] for a, b in edges])
            for arr in (random, perm)]


def report(root):
    verify()
    rng = np.random.default_rng(54804)
    pages, results = [], []
    original = extract()
    for label, gaps in (("full", original), ("fixed", [g for g in original if not g.uncertain])):
        trials = margins(gaps, rng)
        for mode in ("canon", "eva"):
            name = label+"_"+mode
            for page in ("f49v", "f76r", "f66r", "all"):
                subset = [g for g in gaps if page == "all" or g.page == page]
                names, a = matrix(subset, mode)
                r = rank(a)
                valid = rank(np.column_stack((a, [g.delta for g in subset]))) == r
                pages.append({"system": name, "page": page, "gaps": len(subset), "units": len(names),
                              "rank": r, "checks": len(subset)-r, "fits": int(valid),
                              "uniform_denominator": Q**(len(subset)-r)})
            _, t, _ = eliminate(a)
            counts = [int(np.sum(~np.any(t[r:]@b % Q, axis=0))) for b in trials]
            results.append({"system": name, "uniform_exact": counts[0], "whole_page_exact": counts[1]})
            print(name, "exact per 1000 independent / permuted", *counts)
    save(root/"pages.tsv", pages)
    save(root/"controls.tsv", results)


if __name__ == "__main__":
    target = Path(sys.argv[1])
    target.mkdir(exist_ok=True, parents=True)
    report(target)
