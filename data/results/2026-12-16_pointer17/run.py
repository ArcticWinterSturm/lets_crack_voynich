"""I548. Arithmetic compatibility of a pre-line pointer on a 17-place row."""
import sys
from collections import Counter
from pathlib import Path

import numpy as np
from gaps import Q, extract, matrix, row_places, save
from linear import Decoder, directions


def shuffle(gaps, seed):
    runs = []
    pos = row_places()
    for i, g in enumerate(gaps):
        if not i or g.page != gaps[i-1].page or g.left != gaps[i-1].right:
            runs.append([pos[g.start]])
        assert runs[-1][-1] == pos[g.start]
        runs[-1].append(pos[g.end])
    rng = np.random.default_rng(seed)
    return [np.concatenate([np.diff(rng.permutation(run)) for run in runs]) % Q for _ in range(199)]


def distance(dec, b):
    found = dec.search(b)
    if found is None:
        return 4
    dec.witness(b, found)
    return len(found)


def check_plants(dec, rng):
    controls = []
    for errors in (0, 1, 2):
        recovered = []
        for _ in range(32):
            msg = rng.integers(0, Q, size=dec.a.shape[1])
            positions = rng.choice(dec.d.shape[1], errors, replace=False)
            values = rng.integers(1, Q, size=errors)
            b = (dec.a@msg+dec.d[:, positions]@values) % Q
            n = distance(dec, b)
            assert n <= errors
            recovered.append(n)
        controls.append(" ".join(str(recovered.count(i)) for i in range(3)))
    return controls


def run(root):
    all_gaps = extract()
    save(root/"gaps.tsv", [{"gap": g.name, "from": g.start, "to": g.end, "change": g.delta,
                           "variant": int(g.uncertain), "text": g.text} for g in all_gaps])
    summaries, nulls, witnesses, certificates = [], [], [], []
    rng = np.random.default_rng(54803)
    for label, gaps, seed in (("full", all_gaps, 54801),
                              ("fixed", [g for g in all_gaps if not g.uncertain], 54802)):
        b = np.array([g.delta for g in gaps], dtype=np.int64)
        controls = shuffle(gaps, seed)
        keys, d = directions(gaps)
        for mode in ("canon", "eva"):
            name = label+"_"+mode
            units, a = matrix(gaps, mode)
            save(root/(name+".tsv"), [{"gap": g.name, "change": g.delta, **dict(zip(units, row, strict=True))}
                                      for g, row in zip(gaps, a, strict=True)])
            dec = Decoder(a, d)
            plant = check_plants(dec, rng)
            errors = dec.search(b)
            observed = 4 if errors is None else len(errors)
            if errors is not None:
                x = dec.witness(b, errors)
                witnesses.append({"system": name, "edits": " ".join(f"{keys[j]}={v}" for j, v in errors),
                                  "steps": " ".join(f"{k}={v}" for k, v in zip(units, x, strict=True))})
            if observed:
                row = next(h for h in dec.h if (h@b)%Q)
                assert not (row@a % Q).any()
                certificates.append({"system": name, "residue": (row@b)%Q,
                                     "multipliers": " ".join(f"{g.name}={v}" for g, v in zip(gaps, row, strict=True) if v)})
            counts = Counter()
            for i, sample in enumerate(controls):
                n = distance(dec, sample)
                nulls.append({"system": name, "draw": i, "distance": ">3" if n == 4 else n})
                counts[n] += 1
            r = {"system": name, "gaps": len(gaps), "columns": len(units), "rank": dec.rank,
                 "checks": len(gaps)-dec.rank, "events": ">3" if observed == 4 else observed,
                 "random_0_1_2_3_over": " ".join(str(counts[k]) for k in range(5)),
                 "as_close_plus_one": (1+sum(counts[k] for k in range(observed+1)))/200,
                 "plant0": plant[0], "plant1": plant[1], "plant2": plant[2]}
            summaries.append(r)
            print(r, flush=True)
            del dec
    save(root/"summary.tsv", summaries)
    save(root/"shuffles.tsv", nulls)
    if certificates:
        save(root/"contradictions.tsv", certificates)
    if witnesses:
        save(root/"witnesses.tsv", witnesses)


if __name__ == "__main__":
    target = Path(sys.argv[1])
    target.mkdir(parents=True, exist_ok=True)
    run(target)
