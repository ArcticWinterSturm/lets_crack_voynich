"""Count all paths through rch, allowing partial emissions at both ends."""

import re
from collections import Counter, defaultdict
from functools import lru_cache

from mirror import fragments
from priority import screen
from shared import KEYS, machine

PAIR = "qokeeyrchedy"


def index(r):
    starts = defaultdict(list)
    shorter = defaultdict(list)
    legal = Counter()
    for (s, _), opts in r.edges.items():
        for d, w, t in opts:
            if d % 17 == 1:
                legal[s] += 1
            for j in range(len(w)):
                starts[w[j:]].append((s, d, w, t, j))
                for end in range(j + 1, len(w)):
                    shorter[w[j:end]].append((s, d, w, t, j))

    def count(x, aligned=False):
        at = x.index("rch")

        def tag(s, d, w, i):
            if i >= at + 3 or i + len(w) <= at:
                return ()
            return ((i - at, d, w, s, legal[s]),)

        @lru_cache(None)
        def walk(i, s):
            out = Counter()
            for d, w, t in r.edges.get((s, x[i]), ()):
                if x.startswith(w, i) or (not aligned and w.startswith(x[i:])):
                    piece = tag(s, d, w, i)
                    if i + len(w) >= len(x):
                        out[piece] += 1
                    else:
                        for path, n in walk(i + len(w), t).items():
                            out[piece + path] += n
            return out

        paths = Counter()
        candidates = [edge for i in range(1, len(x) + 1) for edge in starts.get(x[:i], ())]
        if not aligned:
            candidates.extend(shorter.get(x, ()))
        for s, d, w, t, j in candidates:
            if aligned and j:
                continue
            if x.startswith(w[j:]) or (not aligned and w[j:].startswith(x)):
                piece = tag(s, d, w, -j)
                if len(w) - j >= len(x):
                    paths[piece] += 1
                else:
                    for path, n in walk(len(w) - j, t).items():
                        paths[piece + path] += n
        return paths

    return count


def forced(paths):
    return bool(paths) and all([(i, d, w) for i, d, w, s, n in path] == [(0, 1, "r"), (1, 35, "ch")] for path in paths)


def contexts(rows):
    for l, x in rows:
        for m in re.finditer("keeyrche", x):
            i, j = m.span()
            yield l, x[max(0, i - 2) : j + 3], x


def main():
    rows = [(l, "".join(s)) for l, s in fragments()]
    for k in KEYS:
        r = machine(k)
        count = index(r)
        two = screen(r, True)
        print(k)
        for x in ("rch", "keeyrche", PAIR, "qokeeyrchey", "skeeyrcheky", "qokeeyrcheey", "qokeeyrchchy", "olkeeyrchs"):
            paths = count(x)
            print(x, paths.total(), count(x, True).total(), forced(paths), two(x).bit_count())
            if x in (PAIR, "qokeeyrcheey"):
                for v, n in paths.items():
                    print(n, v)
        for l, short, x in contexts(rows):
            assert x.count("rch") == 1
            if l == "f113v.5":
                checks = [
                    ("ZL", x),
                    ("local IT", x.replace("rcheey", "rchchy")),
                    ("IT", x.replace("rcheey", "rchchy").replace("qoeear", "qeeeear").replace("arototees", "artotees")),
                ]
            else:
                checks = [("ZL", x)]
            for label, x in checks:
                v = count(x)
                print(l, label, v.total(), count(x, True).total(), forced(v), two(x).bit_count())
                if v and forced(v):
                    print("crossings", sorted(v))
        # Estimate how widely the inference extends. Exclude cases with
        # two rch sites in the same window and count overlapping windows.
        for width in (0, 2, 4, 6, 8):
            freq = Counter()
            for l, x in rows:
                for m in re.finditer("rch", x):
                    i, j = m.span()
                    if i < width or j + width > len(x):
                        continue
                    y = x[i - width : j + width]
                    if y.count("rch") == 1:
                        freq[y] += 1
            assess = {w: count(w) for w in freq}
            print(
                "width",
                width,
                freq.total(),
                sum(n for w, n in freq.items() if assess[w]),
                sum(n for w, n in freq.items() if forced(assess[w])),
                flush=True,
            )


if __name__ == "__main__":
    main()
