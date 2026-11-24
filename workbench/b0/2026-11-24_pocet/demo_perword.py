"""
Scratch: the same members with the turn of the holding disc free for every word (the state may change between words):
how many words of lines 5 and 6 each writes, constant counts against counts on the row.
"""

import time
import itertools
import collections

from box import sources
from bruteforcers.short_programs import round_trip_prefix as rp

import demo_search as ds


def main() -> None:
    lines = sources.f66r.lines("paper")
    five = [w.written for w in lines[4]]
    six = [w.written for w in lines[5]]
    started = time.time()
    best: dict[str, tuple] = {}
    both = collections.Counter()
    for quarter in (1, 2, 3, 4):
        for disc in rp.LETTER_DISCS:
            other = 4 if disc == 3 else 3
            for dial, hold in itertools.product(rp.disc_markers(disc), rp.disc_markers(other)):
                d, h = rp.marker_id(dial), rp.marker_id(hold)
                for head in ds.HEADS:
                    first_table = ds.strings(f"{d}.{head}.1", quarter, d, h)
                    for (knife, ring), tail in itertools.product([(d, other), (h, disc)], ds.HEADS + ds.TAILS):
                        rest_name = f"{knife}.{tail}.{ring}"
                        rest_table = ds.strings(rest_name, quarter, d, h)
                        got = {}
                        for word in set(five + six):
                            got[word] = [t for t in range(68) if any(len(w) >= 2 for w in ds.ways(word, first_table[t], rest_table[t]))]
                        n5 = sum(bool(got[w]) for w in five)
                        n6 = sum(bool(got[w]) for w in six)
                        family = "row" if "row" in head + tail else "const"
                        if got["qokeeody"] and got["qokeody"]:
                            both[family] += 1
                        key = family
                        if key not in best or (n5 + n6) > best[key][0]:
                            best[key] = (n5 + n6, n5, n6, quarter, d, h, head, rest_name, got)
    print(f"{time.time() - started:.0f} s; members writing qokeeody and qokeody (turn free per word): {dict(both)}")
    for family, (total, n5, n6, quarter, d, h, head, rest_name, got) in best.items():
        print(f"best {family}: {n5}/8 + {n6}/8 q{quarter} dial {d} hold {h} prefix {head} rest {rest_name}")
        print("    " + "; ".join(f"{w}:{len(got[w])}T" for w in five + six))


if __name__ == "__main__":
    main()
