"""Post hoc diagnostics of planted true settings under stress and alternative contacts."""

from collections import defaultdict
from pathlib import Path
import sys
import numpy as np
from scipy.optimize import linear_sum_assignment
from verify import load
from export import b


def check(root):
    truth = b.read(root / "truth.tsv")
    scores = b.read(root / "plant_scores.tsv")
    result = []
    for i, t in enumerate(truth):
        items, obs = load(root / f"stress{i}.in")
        head = {"".join(w[:j]) for w in items[:30] for j in range(1, len(w) + 1)}
        suf = {"".join(w[j:]) for w in items[30:48] for j in range(len(w))}
        third = {a + c for a in head for c in suf}
        true = t["truth"]
        best = next(r for r in scores if r["name"] == f"stress{i}")
        letters = [items[48 + int(j)] for j in true]
        cuts = ["".join(w[j:]) for w in letters for j in range(len(w))]
        v = 0
        for g in range(4):
            v += sum(sorted([n for w, n in obs[g].items() if w in third], reverse=True)[:17])
            tail = [
                cuts[int(((ray - int(t["shift"])) % 68 + 0.5) * 25 / 68)]
                for ray in range(17 * g, 17 * g + 17)
            ]
            costs = np.array(
                [
                    [n if w.endswith(x) and w[: -len(x)] in head else 0 for x in tail]
                    for w, n in obs[g + 4].items()
                ]
            )
            a, c = linear_sum_assignment(costs, maximize=True)
            v += int(costs[a, c].sum())
        assert v <= int(best["bound"])
        result.append(
            dict(
                name=best["name"],
                bound=best["bound"],
                truth_score=v,
                truth_tied=int(v == int(best["bound"])),
                first_same_cycle=int(best["best_order"] in true + true),
                ties=best["ties"],
            )
        )
    b.write(root / "stress_check.tsv", result)
    print(
        "Stress maximum reached at true setting",
        sum(z["truth_tied"] for z in result),
        "first maximum cyclic match",
        sum(z["first_same_cycle"] for z in result),
    )
    naive = defaultdict(set)
    for x in items[:30]:
        for y in items[48:]:
            for i in range(1, len(x) + 1):
                for j in range(len(y)):
                    naive["".join(x[:i] + y[j:])].add("".join(x) + "+" + "".join(y))
    examples = []
    for r in b.read(root / "plant_contacts.tsv"):
        before = naive[r["word"]]
        assert set(r["pairs"].split(",")) <= before
        if len(before) > 1 and r["choices"] == "1":
            examples.append(dict(**r, raw=",".join(sorted(before))))
    print("Ambiguous ring-4 cases narrowed to one", len(examples))
    if examples:
        b.write(root / "narrow.tsv", examples)


if __name__ == "__main__":
    check(Path(sys.argv[1]))
