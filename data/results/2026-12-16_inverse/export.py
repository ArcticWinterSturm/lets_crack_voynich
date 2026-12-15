"""Rebuild I533 sequences, withholding all odd-page spellings from the fitter."""

from pathlib import Path
import random, json, sys
from collections import Counter
import design as b

OLD = Path(__file__).resolve().parent.parent / "2026-12-15_blindrings"


def layout():
    rows = [
        r
        for r in b.read(Path("results/2026-12-15_g9control/eva.tsv"))
        if r["page"] not in ("f57v", "f66r") and "qokeeody qokeody qokeody qokar" not in r["real"]
    ]
    split = []
    roles = []
    real = []
    for r in rows:
        words = r["real"].split()
        for i, w in enumerate(words):
            split.append(int(r["odd"]))
            roles.append(
                "single"
                if len(words) == 1
                else "first"
                if not i
                else "final"
                if i == len(words) - 1
                else "interior"
            )
            real.append(w)
    return split, roles, real


def main(root, group):
    split, roles, real = layout()
    manifest = {r["name"]: r for r in b.read(OLD / (group + "_manifest.tsv")) if r["fold"] == "train"}
    summary = []

    def emit(name, inventory, words):
        seq = [" ".join(b.units(w)) for k in b.K for w in inventory[k]]
        groups = [Counter() for _ in range(8)]
        for i, w in enumerate(words):
            if split[i] == 0:
                groups[i % 8][w] += 1
        for counts in groups:
            seq.append(str(len(counts)))
            seq.extend(f"{w} {n}" for w, n in sorted(counts.items()))
        (root / (name + ".in")).write_text("\n".join(seq) + "\n")
        (root / (name + ".eval")).write_text(json.dumps(words))
        for panel in (0, 1):
            ww = [w for w, s in zip(words, split) if s == panel]
            summary.append(
                dict(
                    name=name,
                    panel=panel,
                    tokens=len(ww),
                    types=len(set(ww)),
                    bench_words=sum(any(x in w for x in b.BENCH) for w in ww),
                    **{x: sum(w.count(x) for w in ww) for x in b.BENCH},
                )
            )

    def shuffled(words, seed):
        rng = random.Random(seed)
        out = words.copy()
        for role in sorted(set(roles)):
            ix = [i for i in range(len(words)) if roles[i] == role and not split[i]]
            for i, j in zip(ix, rng.sample(ix, len(ix))):
                out[i] = words[j]
        return out

    for name, inv, panels, extra in b.inputs(root, group):
        if name.startswith("shuffle"):
            continue
        counts = Counter(panels[0])
        lines = []
        for k in b.K:
            lines.append(str(len(inv[k])))
            for w in inv[k]:
                u = b.units(w)
                lines.append(" ".join([str(len(u)), *u]))
        lines.extend(f"{w} {n}" for w, n in sorted(counts.items()))
        assert b.hashlib.sha256(("\n".join(lines) + "\n").encode()).hexdigest() == manifest[name]["input_sha"]
        it = [iter(x) for x in panels]
        words = [next(it[z]) for z in split]
        emit(name, inv, words)
        if name.startswith("plant"):
            i = int(name[-1])
            (root / (name + ".truth")).write_text(json.dumps(extra))
            emit("dealt" + str(i), inv, shuffled(words, 534100 + i))
            swapped = words.copy()
            ix = [j for j, s in enumerate(split) if s == 0]
            for j in random.Random(534200 + i).sample(ix, round(len(ix) * 0.1)):
                swapped[j] = real[j]
            emit("stress" + str(i), inv, swapped)
        if name == "real":
            for i in range(8):
                emit("shuf" + str(i), inv, shuffled(words, 534300 + i))
    b.write(root / (group + "_inventory.tsv"), summary)
    print(group, len(summary) // 2, "streams, all I533 training hashes matched")


if __name__ == "__main__":
    main(Path(sys.argv[1]), sys.argv[2])
