"""
What count after what count: the table of neighbours inside a line, to lay next to the series of ring 3.

Curves of a word: e is one, a bench two; 4 and more are one class. For every pair of neighbouring words: how many
times more often the second count stands after the first than it stands after any word (1.00 is "as anywhere").
The same for the words in shuffled order inside the line would give 1.00 everywhere.

Then: how often a word of n curves is followed by fewer, the same, more; and the same table with the tall sign
of the two words (k or t) to see whether k words are followed by k words.

Run from data/: PYTHONPATH=../scripts uv run --project .. python <this file>
"""

from __future__ import annotations

import re
import sys
from collections import Counter

import label_pages
from curves import curves

RING3 = [("daiin", 0), ("otey", 1), ("ofchey", 3), ("shes", 3), ("okeeod", 2), ("lkeeol", 2), ("dkedar", 1), ("aros", 0), ("chedaiin", 3), ("eeety", 3), ("deeodal", 2), ("tchor", 2), ("tedar", 1), ("dal", 0), ("daiin", 0), ("aiin", 0), ("otal", 0), ("daro", 0)]
TALL = re.compile(r"c?([ktpf])h?")


def main() -> None:
    pages = label_pages.read()
    wheel = Counter(zip((count for _, count in RING3), (count for _, count in RING3[1:] + RING3[:1])))
    print("ring 3, count of a word and of the next word clockwise (round the ring): " + ", ".join(f"{a}>{b} {n}x" for (a, b), n in sorted(wheel.items())))

    for hands in (("1",), ("2",), ("3",), ("2", "3"), ("5",)):
        lines = [["".join(word) for word in line.words] for page in pages.values() if page.hand in hands for line in page.lines if line.kind.startswith("P")]
        pairs = Counter((min(curves(a), 4), min(curves(b), 4)) for line in lines for a, b in zip(line, line[1:]))
        total = sum(pairs.values())
        first = Counter()
        second = Counter()
        for (a, b), n in pairs.items():
            first[a] += n
            second[b] += n
        print(f"\n================ hand {'+'.join(hands)}: {total} pairs of neighbours")
        print("   share of the words by count 0 1 2 3 4+: " + " ".join(f"{100 * second[c] / total:4.1f} %" for c in range(5)))
        print("   rows: count of the first word; columns: count of the second 0 1 2 3 4+; times more often than anywhere (pairs)")
        for a in range(5):
            print(f"   {a if a < 4 else '4+'}:  " + "  ".join(f"{pairs[a, b] * total / (first[a] * second[b]):4.2f} ({pairs[a, b]:4d})" for b in range(5)))

        on_wheel = sum(n for (a, b), n in pairs.items() if (a, b) in wheel)
        expected = sum(first[a] * second[b] / total for (a, b) in wheel)
        print(f"   pairs whose two counts stand as neighbours on ring 3: {on_wheel} ({100 * on_wheel / total:.1f} %), expected from the shares alone {expected:.0f} ({100 * expected / total:.1f} %)")

        down = sum(n for (a, b), n in pairs.items() if b == a - 1)
        up = sum(n for (a, b), n in pairs.items() if b == a + 1)
        print(f"   one down {down}, one up {up}")

        tall = Counter()
        for line in lines:
            signs = [sign(word) for word in line]
            for a, b in zip(signs, signs[1:]):
                if a in "kt" and b in "kt":
                    tall[a, b] += 1
        both = sum(tall.values())
        if both:
            same = tall["k", "k"] + tall["t", "t"]
            k_first = tall["k", "k"] + tall["k", "t"]
            k_second = tall["k", "k"] + tall["t", "k"]
            chance = (k_first * k_second + (both - k_first) * (both - k_second)) / both
            print(f"   neighbours both with k or t: {both}; the same sign {same} ({100 * same / both:.1f} %), from the shares alone {chance:.0f} ({100 * chance / both:.1f} %)   k>k {tall['k', 'k']} k>t {tall['k', 't']} t>k {tall['t', 'k']} t>t {tall['t', 't']}")


def sign(word: str) -> str:
    found = TALL.search(word)
    return found.group(1) if found else "-"


if __name__ == "__main__":
    sys.exit(main())
