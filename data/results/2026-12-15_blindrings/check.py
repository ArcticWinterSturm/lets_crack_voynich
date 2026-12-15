"""Recompute alignment and predictions independently, then produce the word-level comparison."""

import hashlib
from pathlib import Path
import math, json, sys
import numpy as np
from design import K, units, write, read


def direct(layout):
    pieces = {}
    for k in K:
        phase, words = layout[k]
        length = sum(len(units(w)) for w in words)
        for r in range(68):
            p = ((2 * r + 1 - 2 * phase) % 136) * length
            for w in words:
                t = units(w)
                if p < 136 * len(t):
                    a = p // 136
                    pieces[k, r] = (w, "".join(t[: a + 1] if k == 1 else t[a:]))
                    break
                p -= 136 * len(t)
    return pieces


def main(root):
    results = []
    for group in ("plant", "target"):
        locations = read(root / f"{group}_locations.tsv")
        scores = read(root / f"{group}_scores.tsv")
        manifests = read(root / f"{group}_manifest.tsv")[::2]
        for r, m in zip(scores, manifests, strict=True):
            name = r["name"]
            for ext, code in [("in", "input_sha"), ("out", "output_sha")]:
                assert hashlib.sha256((root / (name + "." + ext)).read_bytes()).hexdigest() == m[code]
            records = [a for a in locations if a["name"] == name]
            assert len(records) == 51
            est = np.array([float(a["estimate"]) for a in records])
            target = np.array([float(a["target"]) for a in records])
            ring = np.array([int(a["ring"]) for a in records])
            dist = np.abs(
                (
                    est[None, None, :] * np.array([1, -1])[:, None, None]
                    + np.arange(0, 68, 0.5)[None, :, None]
                    - target
                    + 34
                )
                % 68
                - 34
            )
            for radius, field in ((0.5, "half"), (1, "hits"), (1.5, "wide")):
                assert (dist <= radius + 1e-10).sum(axis=2).max() == int(r[field])
            assert sum((dist[:, :, ring == k] <= 1 + 1e-10).sum(axis=2).max(axis=1) for k in K).max() == int(
                r["independent"]
            )
            data = json.loads((root / (name + ".json")).read_text())
            layout = {int(k): v for k, v in data["order"].items()}
            parts = direct(layout)
            tr, te = data["train"], data["test"]
            words = set()
            for ray in range(68):
                outer, a = parts[1, ray]
                for k in (3, 4):
                    inner, b = parts[k, ray]
                    w = a + b
                    words.add(w)
                    if name == "real":
                        results.append(
                            dict(
                                ray=ray,
                                outer=outer,
                                prefix=a,
                                ring=k,
                                inner=inner,
                                suffix=b,
                                output=w,
                                train=tr.get(w, 0),
                                test=te.get(w, 0),
                            )
                        )
            assert len(words) == int(r["predicted"]) and len(words & set(te)) == int(r["transfer"])
            assert len(words & set(te) - set(tr)) == int(r["novel"])
            assert abs(sum(math.log2(tr.get(w, 0) + 1) for w in words) - float(m["peak"])) < 1e-7
            if "truth" in data:
                orig = direct({int(k): v for k, v in data["truth"].items()})
                assert set(tr) | set(te) <= {orig[1, r][1] + orig[k, r][1] for r in range(68) for k in (3, 4)}
    write(root / "outputs.tsv", results)
    print("41 fits checked by direct cut arithmetic and all 272 joint transformations at three radii")
    print("New on odd pages", sorted({r["output"] for r in results if r["test"] and not r["train"]}))


if __name__ == "__main__":
    main(Path(sys.argv[1]))
