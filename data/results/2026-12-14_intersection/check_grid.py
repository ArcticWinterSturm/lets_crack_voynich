"""Cross-check the grid against earlier scans and explicit single omissions."""
from collections import Counter
from pathlib import Path
import random
import sys
import numpy as np
from join import shifted
from length import index
from panel import panel

HERE = Path(__file__).resolve().parent
BASE = 13*68 + 32


def load(work):
    rows = list(panel())
    n = len(rows)
    grid = np.fromfile(work/"matrix", dtype="u1").reshape(4624, 3*n+1)
    assert (grid[:, -1] == 10).all()
    grid = grid[:, :-1] - ord("0")
    assert grid.max() <= 2 and (grid[:, 2*n:] != 1).all()
    return rows, grid


if __name__ == "__main__":
    work = Path(sys.argv[1])
    rows, grid = load(work)
    n = len(rows)
    old = {}
    for line in (HERE.parent/"2026-12-14_forcing/local_run.txt").read_text().splitlines():
        name, _, ok, length, *_ = line.split()
        if int(length) >= 30:
            old[name] = bool(int(ok))
    assert len(old) == n
    assert all((v == 2) == old[row[0]] for v, row in zip(grid[BASE], rows))
    print("I500 original at (13,32)", n, "agree", sum(old.values()), "exact")
    j = [row[0] for row in rows].index("f111r.17.1")
    lines = (HERE.parent/"2026-12-14_offsets/scan.tsv").read_text().splitlines()
    assert len(lines) == len(grid)
    for i, line in enumerate(lines):
        a,b,_,outcome = line.split()
        assert divmod(i,68) == (int(a),int(b))
        assert (grid[i,j] == 2) == (outcome != "blocked")
    print("I503 f111r.17.1", len(lines), "agree", (grid[:, j] == 2).sum(), "exact")
    samples = (work/"input").read_text().splitlines()[341:]
    assert samples[:2*n] == [r[k] for k in (3,4) for r in rows]
    assert [len(x) for x in samples[2*n:]] == [len(x) for x in samples[:n]]
    rng = random.Random(141503)
    totals = Counter()
    for i in sorted({BASE, 0, 4623, int((grid[:,:n] == 2).sum(1).argmax()),
                     *rng.sample(range(4624), 4)}):
        accepts = index(shifted(*divmod(i,68)))
        for block in range(3):
            part = grid[i, block*n:(block+1)*n]
            for code in (0,1,2):
                pool = np.flatnonzero(part == code).tolist()
                for j in rng.sample(pool, min(5,len(pool))):
                    x = samples[block*n+j]
                    exact = accepts(x)
                    assert exact == (code == 2), (i,block,j)
                    if block < 2 and not exact:
                        edits = [z for z in range(len(x)) if accepts(x[:z]+x[z+1:])]
                        assert bool(edits) == (code == 1), (i,block,j,edits)
                        totals["deletion candidates"] += len(x)
                        totals["rescued" if edits else "rejected"] += 1
                    totals["exact checks"] += 1
    print("Python reference agrees", sorted(totals.items()))
