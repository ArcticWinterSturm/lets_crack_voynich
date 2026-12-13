"""Cross-check the C++ suffix program against exhaustive Python factor queries."""

import subprocess
import sys
from pathlib import Path

from opposite_local import valid
from seam_data import Discs, Split, arcs, cut, layout


def main():
    words = [
        "heeyke",
        "keeyke",
        "eeyshee",
        "qokeechy",
        "qekN",
        "qke",
        "okN",
        "eeeyke",
        "qokN",
        "qokedy",
        "dNoram",
        "ychNshc",
        "qeykNsheeky",
        "lkNchpkche",
    ]
    factors = {x[i:j] for x in words for i in range(len(x)) for j in range(i + 1, len(x) + 1)}
    for h in (8, 15, 32, 52):
        rings = layout(Discs.drawn(), cut.UNIT, False)
        graph = list(arcs(h, rings))
        data = [f"136 {len(graph)}"] + [f"{s} {t} {d} {w}" for s, t, d, w in graph] + ["0 0 " + w for w in words]
        answer = subprocess.check_output(
            [str(Path(sys.argv[1]) / "seam_dp"), "4"], input="\n".join(data) + "\n", text=True
        )
        got = {line.split()[-1] for line in answer.splitlines()}
        reader = Split(rings, (h, h))
        free = valid(reader, h, "free", factors)
        half = valid(reader, h, "opposite", free) | {""}
        expected = {x for x in free - half if x[1:] in half and x[:-1] in half}
        assert got == expected, (got, expected)
        print(h, len(factors), sorted(got), flush=True)


if __name__ == "__main__":
    main()
