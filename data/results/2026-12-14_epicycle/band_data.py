"""Find recurrent q-to-q strings without imposing group boundaries."""

import sys
from collections import Counter
from pathlib import Path

from orbit_data import Mirror, qwindows, rows, states


def main():
    directory = Path(sys.argv[1])
    counts = Counter(x for _, _, text in rows() for x in qwindows(text))
    selected = sorted((x for x in counts if counts[x] >= 5), key=lambda x: (-counts[x], x))
    print("types", len(selected), "events", sum(counts[x] for x in selected))
    with (directory / "recurrent").open("w") as stream:
        for i, x in enumerate(selected):
            print(i, counts[x], x, file=stream)
            print(i, counts[x], x)
    rings = Mirror(False).rings
    for h in range(68):
        graph = states(rings, h)
        assert not any("q" in w[1:] for a in graph.values() for _, _, w in a)
        with (directory / f"band_graph{h}").open("w") as out:
            for (s, _), arcs in sorted(graph.items()):
                for v, d, w in arcs:
                    print(s, v, d, w, file=out)


if __name__ == "__main__":
    main()
