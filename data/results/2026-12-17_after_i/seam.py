"""Which retained-state commands admit each masked pair?"""

import argparse
import random
import re
import sys
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent / "2026-12-17_unwritten"))
from commands import MOVES, Panel, combined, corpus, save, steps
from dial import ALL, N, bits
from canon_alphabet import UNIT

HOMES = (18, 31)
READERS = [(h, m) for h in HOMES for m in (False, True)]


def name(h, m):
    return f"h{h+1}_{'many' if m else 'one'}"


def normalize(w):
    return re.sub("ai+n", "aiin", w)


@lru_cache(None)
def cutpoints(word, many):
    return [0] + ([m.end() for m in UNIT.finditer(word)] if many else [len(word)])


class Reach:
    """One free input per stroke. Store every attainable position."""

    def __init__(self, h):
        self.h = h
        self.panel = Panel([], h)
        self.inv = self.panel.prev

    @lru_cache(None)
    def ends(self, word, many):
        cuts = cutpoints(word, many)
        states = [ALL] + [0] * (len(cuts) - 1)
        for i, start in enumerate(cuts[:-1]):
            if states[i]:
                for k in range(i + 1, len(cuts)):
                    for p, j in self.panel.contacts(word[start : cuts[k]]):
                        if states[i] >> self.inv[0][j][p] & 1:
                            states[k] |= 1 << j
        return states[-1]

    @lru_cache(None)
    def origins(self, word, many):
        cuts = cutpoints(word, many)
        able = [0] * (len(cuts) - 1) + [ALL]
        for i in reversed(range(1, len(cuts) - 1)):
            for k in range(i + 1, len(cuts)):
                for p, j in self.panel.contacts(word[cuts[i] : cuts[k]]):
                    if able[k] >> j & 1:
                        able[i] |= 1 << self.inv[0][j][p]
        origins = [0] * len(MOVES)
        for k in range(1, len(cuts)):
            for p, j in self.panel.contacts(word[: cuts[k]]):
                if able[k] >> j & 1:
                    for d, prev in enumerate(self.inv):
                        origins[d] |= 1 << prev[j][p]
        return tuple(origins)

    def test(self, a, b, many):
        first = self.ends(a, many)
        return sum(1 << d for d, origins in enumerate(self.origins(b, many)) if origins & first)

    def slow(self, a, b, many):
        """Forward sets only, with the extra movement between words."""

        def walk(word, initial):
            cuts = cutpoints(word, many)
            states = [set() for _ in cuts]
            states[0] = initial
            for i, t in enumerate(cuts[:-1]):
                for k in range(i + 1, len(cuts)):
                    for p, j in self.panel.contacts(word[t : cuts[k]]):
                        if (j + self.h - p) % N in states[i]:
                            states[k].add(j)
            return states[-1]

        first = walk(a, set(range(N)))
        return sum(1 << d for d, m in enumerate(MOVES) if walk(b, {(j + m) % N for j in first}))


def samples(data, back):
    for line in data.values():
        for i in range(len(line) - 1):
            a, b = line[i : i + 2]
            if not (a["clean"] and b["clean"] and b["space"]):
                continue
            t = a if not back else b
            ending = UNIT.findall(t["word"])[-1:]
            if not ending or ending[0] not in ("ain", "aiin"):
                continue
            yield dict(
                locus=t["locus"],
                position=t["position"],
                page=t["page"],
                fold=t["fold"],
                spelling=t["word"],
                short=int(ending[0] == "ain"),
                target=normalize(t["word"]),
                first=normalize(a["word"]),
                second=normalize(b["word"]),
            )


def collect(out):
    data = corpus("zl")
    readers = {h: Reach(h) for h in HOMES}
    for back in (False, True):
        rows = list(samples(data, back))
        for i, row in enumerate(rows):
            a, b = row["first"], row["second"]
            for h, many in READERS:
                r = readers[h]
                mask = r.test(a, b, many)
                row[name(h, many)] = mask
                if i % 31 == 0:
                    assert r.slow(a, b, many) == mask
                if many:
                    assert row[name(h, False)] & ~mask == 0
        print("back" if back else "forward", len(rows), "sites", len(rows[::31]) * 4, "checks")
        save(out / ("before.tsv" if back else "after.tsv"), rows)


def plant():
    h = 18
    rng = random.Random(1559)
    r = Reach(h)
    anchor = "daiin"
    ends = tuple(bits(r.ends(anchor, False)))
    assert ends
    table = [[0] * len(MOVES) for _ in range(2)]
    for i in range(2000):
        short = i % 2
        move = 17 * short
        s = rng.choice(ends)
        while True:
            p = rng.randrange(N)
            j = steps(h, move)[0][s][p]
            opts = combined(rng.choice((3, 4)), j, p)
            if opts:
                w = rng.choice(opts)
                if normalize(w) == w:
                    break
        mask = r.test(anchor, w, False)
        assert mask >> MOVES.index(move) & 1
        for d in bits(mask):
            table[short][d] += 1
    print("commands", MOVES, "long", table[0], "short", table[1])
    print("best shared", max(map(sum, zip(*table))), "best separate", sum(map(max, table)))
    assert [MOVES[row.index(max(row))] for row in table] == [0, 17]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    if args.out:
        collect(args.out)
    else:
        plant()
