"""
Scratch: members of `one` and `next` (first letter, second letter, every later letter), the prefix of ring 1 or ring 3,
every kind by count or on the row in every role; per member the words of f66r lines 5 and 6 written with one turn of
the holding disc per line and with the turn free per word. Turns as 68-bit masks per piece string.
"""

import sys
import time
import itertools
import functools
import collections

from box import sources
from bruteforcers.short_programs import round_trip_prefix as rp

import demo_search as ds

KINDS = tuple(dict.fromkeys(ds.HEADS + ds.TAILS))
FULL = (1 << 68) - 1


@functools.cache
def masks(name: str, quarter: int, dial: str, hold: str) -> dict[str, int]:
    out: dict[str, int] = collections.defaultdict(int)
    for turn, row in enumerate(ds.strings(name, quarter, dial, hold)):
        for piece in row:
            if piece:
                out[piece] |= 1 << turn
    return dict(out)


def splits(word: str, parts: int) -> list[tuple[str, ...]]:
    if parts == 1:
        return [(word,)]
    return [(word[:k],) + rest for k in range(1, len(word)) for rest in splits(word[k:], parts - 1)]


def family(name: str) -> str:
    return "row" if "row" in name else "const"


def main() -> None:
    lines = sources.f66r.lines("paper")
    five = [w.written for w in lines[4]]
    six = [w.written for w in lines[5]]
    words = list(dict.fromkeys(five + six))
    discs = [int(one) for one in sys.argv[1:]] or [3, 4]
    started = time.time()
    results = []
    for quarter in (1, 2, 3, 4):
        for disc in discs:
            other = 4 if disc == 3 else 3
            for dial, hold in itertools.product(rp.disc_markers(disc), rp.disc_markers(other)):
                d, h = rp.marker_id(dial), rp.marker_id(hold)
                third = h if disc == 3 else d
                prefixes = [f"{d}.{k}.1" for k in ds.HEADS] + [f"{third}.{k}.3" for k in ds.HEADS]
                rests = [f"{knife}.{k}.{ring}" for (knife, ring) in ((d, other), (h, disc), (d, 1)) for k in KINDS]
                pm = {p: masks(p, quarter, d, h) for p in prefixes}
                rm = {r: masks(r, quarter, d, h) for r in rests}
                two: dict[tuple, dict[str, int]] = collections.defaultdict(lambda: collections.defaultdict(int))
                more: dict[tuple, dict[str, int]] = collections.defaultdict(lambda: collections.defaultdict(int))
                for word in words:
                    for parts in (2, 3, 4):
                        for split in splits(word, parts):
                            ps = [(p, m[split[0]]) for p, m in pm.items() if split[0] in m]
                            if not ps:
                                continue
                            a_s = [(r, m[split[1]]) for r, m in rm.items() if split[1] in m]
                            if not a_s:
                                continue
                            if parts == 2:
                                for (p, mp), (a, ma) in itertools.product(ps, a_s):
                                    if mp & ma:
                                        two[(p, a)][word] |= mp & ma
                                continue
                            later = split[2:]
                            bs = [(r, functools.reduce(lambda x, y: x & y, (m[s] for s in later))) for r, m in rm.items() if all(s in m for s in later)]
                            for (p, mp), (a, ma), (b, mb) in itertools.product(ps, a_s, bs):
                                both = mp & ma & mb
                                if both:
                                    more[(p, a, b)][word] |= both
                configs = set(more) | {(p, a, a) for p, a in two}
                for p, a, b in configs:
                    got = {w: two.get((p, a), {}).get(w, 0) | more.get((p, a, b), {}).get(w, 0) for w in words}
                    one = a == b
                    if not (got["qokeeody"] and got["qokeody"]):
                        continue
                    per_line5 = max(sum(bool(got[w] >> t & 1) for w in five) for t in range(68))
                    per_line6 = max(sum(bool(got[w] >> t & 1) for w in six) for t in range(68))
                    per_word5 = sum(bool(got[w]) for w in five)
                    per_word6 = sum(bool(got[w]) for w in six)
                    label = f"{family(p)}/{family(a)}/{family(b)}" + (" one" if one else " next")
                    results.append((per_line5, per_line6, per_word5, per_word6, label, quarter, d, h, p, a, b))
        print(f"q{quarter} done, {len(results)} so far, {time.time() - started:.0f} s", flush=True)
    by_label = collections.defaultdict(list)
    for row in results:
        by_label[row[4]].append(row)
    for label, rows in sorted(by_label.items()):
        line_best = max(rows, key=lambda r: (r[0] + r[1], r[2] + r[3]))
        word_best = max(rows, key=lambda r: (r[2] + r[3], r[0] + r[1]))
        print(f"{label}: {len(rows)} members write qokeeody and qokeody (turn free per word)")
        print(f"   best, one turn a line: line 5 {line_best[0]}/8, line 6 {line_best[1]}/8: q{line_best[5]} {line_best[8]} | {line_best[9]} | {line_best[10]}")
        print(f"   best, turn free a word: line 5 {word_best[2]}/8, line 6 {word_best[3]}/8: q{word_best[5]} {word_best[8]} | {word_best[9]} | {word_best[10]}")
    print(f"{time.time() - started:.0f} s")


if __name__ == "__main__":
    main()
