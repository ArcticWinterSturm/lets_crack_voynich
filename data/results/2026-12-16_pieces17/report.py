"""Summarise the frozen I535 fits. No parameter selection."""
import sys
import statistics
from pathlib import Path
import design as b

root = Path(sys.argv[1])
scores = b.read(root / "target_scores.tsv")
assert len(scores) == 41
for name in ("real", "deal", "shuffle", "false", "b0", "b5"):
    rows = [r for r in scores if r["name"].startswith(name)]
    assert len(rows) == (1 if name == "real" else 8)
    assert all(int(r["rev_bound"]) < int(r["train"]) for r in rows)

    def report(col):
        z = [int(r[col]) for r in rows]
        return str(z[0]) if len(rows) == 1 else f"{statistics.median(z):g} [{min(z)}, {max(z)}]"

    print("|", name, "|", " | ".join(report(c) for c in (
        "free", "any_bound", "rev_bound", "rev_train", "rev_test")), "|")
    print("counts above B", *(sum(int(r[k]) > int(scores[0][k]) for r in rows)
                              for k in ("free", "rev_bound", "rev_test")))
print("reversibility penalty proven", sum(int(r["any_train"]) > int(r["rev_bound"]) for r in scores))
