"""
Scratch: three roles by place in the word, as the brief has them: P the first letter (a head kind), M every middle letter
(any kind), Z the last letter (a tail kind); 2 to 4 letters a word (P+Z, P+M+Z, P+M+M+Z). The members that write
qokeeody and qokeody in quarter 4, then lines 5 and 6 with one turn a line, each line its own quarter.
"""

import sys
import time
import itertools
import collections

from box import sources
from bruteforcers.short_programs import round_trip_prefix as rp

import demo_next as dn

TAILS = dn.ds.TAILS


def anyq(name, d, h):
    out = collections.defaultdict(int)
    for q in (1, 2, 3, 4):
        for piece, m in dn.masks(name, q, d, h).items():
            out[piece] |= m
    return dict(out)


def written(pm: dict, mm: dict, zm: dict, words: list[str]) -> dict[str, int]:
    out = {}
    for word in words:
        got = 0
        for parts in (2, 3, 4):
            for split in dn.splits(word, parts):
                if split[0] not in pm or split[-1] not in zm or any(s not in mm for s in split[1:-1]):
                    continue
                m = pm[split[0]] & zm[split[-1]]
                for s in split[1:-1]:
                    m &= mm[s]
                got |= m
        out[word] = got
    return out


def best_line(got: dict[str, int], line: list[str]) -> tuple[int, int]:
    return max((sum(bool(got[w] >> t & 1) for w in line), t) for t in range(68))


def main() -> None:
    lines = sources.f66r.lines("paper")
    five = [w.written for w in lines[4]]
    six = [w.written for w in lines[5]]
    disc = int(sys.argv[1])
    other = 4 if disc == 3 else 3
    started = time.time()
    rows = []
    for dial, hold in itertools.product(rp.disc_markers(disc), rp.disc_markers(other)):
        d, h = rp.marker_id(dial), rp.marker_id(hold)
        third = h if disc == 3 else d
        prefixes = [f"{d}.{k}.1" for k in dn.ds.HEADS] + [f"{third}.{k}.3" for k in dn.ds.HEADS]
        knives = ((d, other), (h, disc), (d, 1))
        middles = [f"{knife}.{k}.{ring}" for knife, ring in knives for k in dn.KINDS]
        lasts = [f"{knife}.{k}.{ring}" for knife, ring in knives for k in TAILS]
        masks = {q: {name: anyq(name, d, h) for name in prefixes + middles} for q in (1, 2, 3, 4)}
        anchors = []
        for word in ("qokeeody", "qokeody"):
            here = set()
            for parts in (2, 3, 4):
                for split in dn.splits(word, parts):
                    ps = [p for p in prefixes if split[0] in masks[4][p]]
                    zs = [z for z in lasts if split[-1] in masks[4][z]]
                    if not ps or not zs:
                        continue
                    ms = [m for m in middles if all(s in masks[4][m] for s in split[1:-1])] if parts > 2 else [None]
                    for p, z in itertools.product(ps, zs):
                        if masks[4][p][split[0]] & masks[4][z][split[-1]]:
                            here.update((p, m, z) for m in ms)
            anchors.append(here)
        members = set()
        for p, m, z in anchors[0] | anchors[1]:
            for mid in ([m] if m is not None else middles):
                if all((p, mid, z) in one or (p, None, z) in one for one in anchors):
                    members.add((p, mid, z))
        for p, mid, z in members:
            if True:
                got5 = written(masks[4][p], masks[4][mid], masks[4][z], ["qokeeody", "qokeody"] + five)
                if not (got5["qokeeody"] and got5["qokeody"]):
                    continue
                line5, t5 = best_line(got5, five)
                six_by_q = []
                for q in (1, 2, 3, 4):
                    got6 = written(masks[q][p], masks[q][mid], masks[q][z], six)
                    line6, t6 = best_line(got6, six)
                    six_by_q.append((line6, sum(bool(got6[w]) for w in six), q, t6, got6))
                line6, free6, q6, t6, got6 = max(six_by_q, key=lambda r: (r[0], r[1]))
                rows.append((line5, line6, free6, q6, t5, t6, d, h, p, mid, z, got5, got6))
            if m is None:
                pass
    unique = {}
    for r in rows:
        unique[r[6:11]] = r
    rows = list(unique.values())
    rows.sort(key=lambda r: (-(r[0] + r[1]), -r[2]))
    print(f"disc {disc}: {len(rows)} members write the pair; {time.time() - started:.0f} s")
    print("line 5 / line 6 (one turn a line, line 6 its own quarter): members", sorted(collections.Counter((r[0], r[1]) for r in rows).items(), reverse=True)[:12])
    for r in rows[:12]:
        line5, line6, free6, q6, t5, t6, d, h, p, mid, z, got5, got6 = r
        print(f"  {line5}/8 + {line6}/8 (line 6 free {free6}/8, quarter {q6}, T5 {t5}, T6 {t6}): dial {d} hold {h}: P {p} | M {mid} | Z {z}")
        print(f"     line 6 written: {[w for w in six if got6[w] >> t6 & 1]}; not: {[w for w in six if not got6[w] >> t6 & 1]}")


if __name__ == "__main__":
    main()
