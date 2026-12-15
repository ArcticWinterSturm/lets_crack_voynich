"""Supply the frozen I534 fitter with clean streams from a newly seeded I533 generator."""
from collections import Counter
import hashlib
import json
from pathlib import Path
import sys

from export import OLD, b, layout


def main(root):
    original = (OLD / "design.py").read_text()
    assert original.count("533100 + rep") == 1
    assert Path(b.__file__).read_text() == original.replace("533100 + rep", "534400 + rep")
    split, _, _ = layout()
    summary = []
    for name, inventory, panels, truth in b.inputs(root, "plant"):
        it = [iter(x) for x in panels]
        words = [next(it[s]) for s in split]
        assert all(not list(part) for part in it)
        lines = [" ".join(b.units(w)) for k in b.K for w in inventory[k]]
        for g in range(8):
            counts = Counter(w for i, w in enumerate(words) if i % 8 == g and not split[i])
            lines.append(str(len(counts)))
            lines.extend(f"{w} {n}" for w, n in sorted(counts.items()))
        encoded = ("\n".join(lines) + "\n").encode()
        (root / f"{name}.in").write_bytes(encoded)
        (root / f"{name}.eval").write_text(json.dumps(words))
        (root / f"{name}.truth").write_text(json.dumps(truth))
        for panel, ww in enumerate(panels):
            summary.append(dict(
                name=name, seed=534400 + int(name[-1]), panel=panel, tokens=len(ww),
                types=len(set(ww)), bench_words=sum(any(x in w for x in b.BENCH) for w in ww),
                **{x: sum(w.count(x) for w in ww) for x in b.BENCH},
                input_sha=hashlib.sha256(encoded).hexdigest(),
            ))
    assert len({r["input_sha"] for r in summary}) == 8
    b.write(root / "fresh_inventory.tsv", summary)


if __name__ == "__main__":
    main(Path(sys.argv[1]))
