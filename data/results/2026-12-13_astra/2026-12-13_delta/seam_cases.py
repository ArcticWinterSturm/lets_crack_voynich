"""Measure breaks around the three motifs and around their shorter shared contexts."""

from collections import Counter, defaultdict
from functools import lru_cache

from opposite_gaps import CASES
from orientation import PAT, corpus


@lru_cache(2)
def lines(reading="remotefox"):
    result = []
    for loc, _, parts in corpus(reading):
        raw = "".join(parts)
        marks = set()
        k = 0
        for w in parts[:-1]:
            k += len(w)
            marks.add(k)
        covered = set()
        for m in PAT.finditer(raw):
            covered.update(range(m.start() + 1, m.end()))
        # Never move a gap from inside an n unit to either edge.
        gaps = "".join("1" if j in marks else "0" for j in range(len(raw)) if j not in covered)
        result.append((loc, PAT.sub("N", raw), gaps))
    return result


def audit():
    sample = lines()
    print("fragments", len(sample), "normalized length", sum(len(x) for _, x, g in sample))
    controls = {"yk": 1, "ys": 1, "eyk": 2, "eys": 2, "eyke": 2, "eysh": 2, "eeyke": 3, "eeysh": 3, "eeyshe": 3}
    for motif, k in controls.items():
        stats = Counter()
        for _, text, mask in sample:
            i = text.find(motif)
            while i >= 0:
                outside = not any(
                    text[a : a + len(z)] == z and a + len(z) >= i + len(motif)
                    for z in CASES
                    for a in range(max(0, i - len(z) + len(motif)), i + 1)
                )
                if outside:
                    stats["seen"] += 1
                    stats["cross"] += "1" in mask[i + 1 : i + len(motif)]
                    stats["after_y"] += int(mask[i + k])
                i = text.find(motif, i + 1)
        print("outside motifs", motif, stats["seen"], stats["cross"], stats["after_y"])
    for n in (6, 7):
        counts = defaultdict(Counter)
        pages = defaultdict(set)
        for loc, x, g in sample:
            for i in range(len(x) - n + 1):
                w = x[i : i + n]
                counts[w]["1" in g[i + 1 : i + n]] += 1
                pages[w].add(loc.split(".")[0])
        for context in ("all", "yk/ys", "eyk/eys", "eeyk/eeys"):
            terms = [
                w
                for w, c in counts.items()
                if 13 <= sum(c.values()) <= 17
                and len(pages[w]) >= 10
                and not any(z in w for z in CASES)
                and (context == "all" or any(t in w for t in context.split("/")))
            ]
            print(
                n,
                context,
                len(terms),
                sum(counts[w][False] == 0 for w in terms),
                sum(counts[w][True] for w in terms),
                sum(sum(counts[w].values()) for w in terms),
            )


if __name__ == "__main__":
    audit()
