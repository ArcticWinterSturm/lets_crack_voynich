"""Run the frozen target loop in three batches to fit a 120 second process limit."""
import sys
from pathlib import Path
import bounds as m

root, part = Path(sys.argv[1]), int(sys.argv[2])
assert part in range(3) and (root / "passed").exists()
# Use the exact same score and output fields as bounds.main, writing each batch separately.
results, details = [], []
for i, (name, inv, panels) in enumerate(m.sources(root)):
    if i // 14 != part:
        continue
    out, rows = m.score(name, inv, panels)
    results.append(out)
    details.extend(rows)
    print(name, *(out[k] for k in ("free", "any_bound", "rev_bound", "any_train",
                                   "rev_train", "free_test", "rev_test")), flush=True)
assert len(results) == (14, 14, 13)[part]
for label, rows in (("scores", results), ("benches", details)):
    m.b.write(root / f"part{part}_{label}.tsv", rows)
    if part == 2:
        combined = [r for j in range(3) for r in m.b.read(root / f"part{j}_{label}.tsv")]
        assert len({r["name"] for r in combined}) == 41
        m.b.write(root / f"target_{label}.tsv", combined)
