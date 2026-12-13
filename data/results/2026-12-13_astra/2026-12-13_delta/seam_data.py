"""Supply the same initial states as the clipped-substring test, including (0,0)."""

import subprocess
import sys
from pathlib import Path

from opposite_local import Discs, Split, compact, cut, layout
from seam_cases import lines


def arcs(h, rings):
    reader = Split(rings, (h, h))
    for (s, _), moves in reader.options.items():
        g, l = s
        for w, t, p, _, k in moves:
            v = t[0] * 2 + k - 3
            d = (p - l + h) % 68
            if (l - h) % 68 == 0:
                yield 2 * g, v, d, compact(w)
            if (l - g - h) % 68 == 0:
                yield 2 * g + 1, v, d, compact(w)
            if s == (0, 0) and h:
                # The exceptional fresh setting may supply the first movement only.
                yield -1, v, d, compact(w)


def run(work, h, name, atom, runs, records, masks):
    graph = list(arcs(h, layout(Discs.drawn(), atom, runs)))
    data = [f"136 {len(graph)}"] + [f"{u} {v} {d} {w}" for u, v, d, w in graph]
    data.extend("0 0 " + x for loc, x, g in records)
    with (work / f"min-{h}-{name}").open("w") as out:
        subprocess.run(
            [str(work / "seam_dp"), *map(str, masks)], input="\n".join(data) + "\n", text=True, stdout=out, check=True
        )
    print(h, name, len(records), flush=True)


if __name__ == "__main__":
    work = Path(sys.argv[1])
    records = lines()
    for h in map(int, sys.argv[2:]):
        run(work, h, "unit", cut.UNIT, False, records, [4, 7, 1, 2, 8])
        if h == 8:
            run(work, h, "runs", cut.UNIT, True, records, [4, 7])
            run(work, h, "sign", cut.SIGN, True, records, [4, 7])
            run(work, h, "zl", cut.UNIT, False, lines("zl"), [4, 7])
