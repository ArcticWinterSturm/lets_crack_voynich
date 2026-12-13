"""Exact whole-fragment runs and within-fragment controls across all offsets."""

import subprocess
import sys
from pathlib import Path
from random import Random

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "2026-12-13_motion"))
from quarter import Discs, Quarter, cut, fragments, layout


def prepare(rows, n):
    rng = Random(17071)
    pools = [["".join(s) for l, s in rows]]
    for interior in (False, True):
        for _ in range(n):
            col = []
            for l, s in rows:
                a = s[1:-1] if interior else s[:]
                rng.shuffle(a)
                if interior:
                    a = [s[0], *a, s[-1]] if len(s) > 1 else s
                col.append("".join(a))
            pools.append(col)
    return pools


def run(binary, pools, machines):
    texts = list(dict.fromkeys(x for pool in pools for x in pool))
    assert all(x and x.isascii() and not any(c.isspace() for c in x) for x in texts)
    ids = {x: i for i, x in enumerate(texts)}
    idx = np.array([[ids[x] for x in pool] for pool in pools])
    with subprocess.Popen([binary], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True) as proc:
        proc.stdin.write(str(len(texts)) + "\n" + "\n".join(texts) + "\n")
        for label, r in machines:
            states = {s: i for i, s in enumerate(sorted(r.start))}
            edges = [f"{states[s]} {states[t]} {w}" for (s, _), out in r.edges.items() for w, t in out]
            proc.stdin.write(f"{len(states)} {len(edges)}\n" + "\n".join(edges) + "\n")
            proc.stdin.flush()
            ans = proc.stdout.readline().strip()
            assert len(ans) == len(texts)
            for i in range(0, len(texts), max(1, len(texts) // 12)):
                assert (ans[i] == "1") == bool(r.run(texts[i], r.start))
            yield label, (np.frombuffer(ans.encode(), dtype="S1") == b"1")[idx]
        proc.stdin.close()
        assert proc.wait() == 0


def machines():
    rings = layout(Discs.drawn(), cut.SIGN, True)
    for shift in range(68):
        yield shift, Quarter(rings, shift, False, "either")


def main():
    rows = [(l, s) for l, s in fragments() if not l.startswith("f108v.") and len("".join(s)) >= 20]
    n = 19
    pools = prepare(rows, n)
    print("rows", len(rows), "shift observed whole interior")
    for shift, values in run(sys.argv[1], pools, machines()):
        counts = values.sum(axis=1)
        print(shift, *counts, flush=True)


if __name__ == "__main__":
    main()
