"""Check artificial channels first, then compare the manuscript to shuffled signs."""

import dataclasses
import numpy as np
from signs import save
from signs import tails
from signs import sites
from signs import Design
from signs import SCOPES
from signs import MATCHES
from signs import TARGETS


def calibrate(d: Design, rng: np.random.Generator) -> tuple[int, np.ndarray]:
    counts = np.zeros((2, len(TARGETS)), dtype=int)
    alarms = 0
    for _ in range(32):
        codes = d.shuffles(rng, 399, False)
        original = np.column_stack([d.energy(codes, x) for x in d.columns])
        alarms += int(tails(original)[1].min() <= 0.05)
        for i, strength in enumerate((0.3, 0.5)):
            for j in range(len(TARGETS)):
                scores = original.copy()
                scores[:, j] = d.energy(codes, d.plant(rng, codes[0], j, strength))
                counts[i, j] += int(tails(scores)[1][j] <= 0.05)
    return alarms, counts


def main() -> None:
    rows = sites()
    designs = {(s, m): Design(rows, s, m) for s in SCOPES for m in MATCHES}
    controls = []
    for i, ((s, m), d) in enumerate(designs.items()):
        alarms, counts = calibrate(d, np.random.default_rng(45120 + i))
        print(s, m, len(d.cells), len(d.rows), "alarms", alarms, "plant 30/50", counts.tolist(), flush=True)
        for j, t in enumerate(TARGETS):
            controls.append(
                dict(
                    scope=s,
                    match=m,
                    target=t,
                    cells=len(d.cells),
                    movable=len(d.rows),
                    alarms=alarms,
                    plant30=counts[0, j],
                    plant50=counts[1, j],
                )
            )

    save("power.tsv", controls)
    save("sites.tsv", [dataclasses.asdict(row) for row in rows])
    results = []
    for i, ((s, m), d) in enumerate(designs.items()):
        codes = d.shuffles(np.random.default_rng(72510 + i), 3999, True)
        scores = np.column_stack([d.energy(codes, x) for x in d.columns])
        z, p = tails(scores)
        print(s, m, "z", z.round(2), "adjusted", p)
        for j, t in enumerate(TARGETS):
            raw = np.mean(scores[:, j] >= scores[0, j] - 1e-10)
            results.append(
                dict(
                    scope=s,
                    match=m,
                    target=t,
                    energy=round(scores[0, j], 6),
                    shuffled=round(scores[1:, j].mean(), 6),
                    z=round(z[j], 4),
                    raw=raw,
                    adjusted=p[j],
                )
            )
    save("scores.tsv", results)


if __name__ == "__main__":
    main()
