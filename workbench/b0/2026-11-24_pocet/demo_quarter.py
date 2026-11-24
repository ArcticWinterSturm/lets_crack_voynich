"""
Scratch: the members that write qokeeody and qokeody (quarter 4), each with the quarter of its letters chosen per line:
line 6 with its own quarter and its own turn, and the words it writes there.
"""

import sys
import time
import itertools
import collections

from box import sources
from bruteforcers.short_programs import round_trip_prefix as rp

import demo_next as dn


def words_written(p: str, a: str, b: str, quarter: int, d: str, h: str, words: list[str]) -> dict[str, int]:
    pm, am, bm = dn.masks(p, quarter, d, h), dn.masks(a, quarter, d, h), dn.masks(b, quarter, d, h)
    out = {}
    for word in words:
        got = 0
        for parts in (2, 3, 4):
            for split in dn.splits(word, parts):
                if split[0] not in pm or split[1] not in am or any(s not in bm for s in split[2:]):
                    continue
                m = pm[split[0]] & am[split[1]]
                for s in split[2:]:
                    m &= bm[s]
                got |= m
        out[word] = got
    return out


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
        rests = [f"{knife}.{k}.{ring}" for (knife, ring) in ((d, other), (h, disc), (d, 1)) for k in dn.KINDS]
        pm = {p: dn.masks(p, 4, d, h) for p in prefixes}
        rm = {r: dn.masks(r, 4, d, h) for r in rests}
        good = [(p, a) for p in prefixes for a in rests if any(pm[p].get(s[0], 0) & rm[a].get(s[1], 0) for s in dn.splits("qokeody", 2))]
        for p, a in good:
            for b in rests:
                got5 = words_written(p, a, b, 4, d, h, ["qokeeody", "qokeody"] + five)
                if not (got5["qokeeody"] and got5["qokeody"]):
                    continue
                line5 = max(sum(bool(got5[w] >> t & 1) for w in five) for t in range(68))
                best6 = (0, 0, None)
                for quarter in (1, 2, 3, 4):
                    got6 = words_written(p, a, b, quarter, d, h, six)
                    line6 = max(sum(bool(got6[w] >> t & 1) for w in six) for t in range(68))
                    free6 = sum(bool(got6[w]) for w in six)
                    best6 = max(best6, (line6, free6, quarter, got6), key=lambda r: (r[0], r[1]))
                rows.append((line5, best6[0], best6[1], best6[2], d, h, p, a, b, best6[3]))
    rows.sort(key=lambda r: (-r[1], -r[0], -r[2]))
    print(f"{len(rows)} members write the pair; {time.time() - started:.0f} s")
    print("line 6 words with its own quarter and one turn: members", sorted(collections.Counter(r[1] for r in rows).items(), reverse=True))
    print("line 6 words with its own quarter, turn free a word: members", sorted(collections.Counter(r[2] for r in rows).items(), reverse=True))
    for r in rows[:15]:
        line5, line6, free6, q6, d, h, p, a, b, got6 = r
        print(f"  line 5 {line5}/8, line 6 {line6}/8 (free {free6}/8) in quarter {q6}: dial {d} hold {h}: {p} | {a} | {b}; line 6 written: {[w for w in six if got6[w]]}")


if __name__ == "__main__":
    main()
