"""
Second count, claim (b): between neighbouring words of a line the count of curves steps one down more often
than one up, and after a word with no curve comes a word with three or more.

Curves of a word: e is one, a bench (ch, sh) two; a tall sign inside a bench (cth, ckh, cph, cfh) is counted
0 or 2, both are printed. Text: paragraph loci, by hand, in every form of the corpus (raw transcription read
by label_pages, and the stacks of corpus.py). Nothing is merged.

Deals (the words of the same text in another order, mean of DEALS deals):
  line      the words of every line in a new order
  seam      a word changes place only with a word of the same page with the same first and last glyph
            (order_beyond_seam.seam_shuffle)
  place     a word changes place only with a word of the same page that stands at the same place of its line
            (first, second, ..., sixth and further, last)
  both      seam and place together

Run from data/: PYTHONPATH=../scripts:<this dir> uv run --project .. --with quickjs --with cairosvg python <this file>
"""

from __future__ import annotations

import sys
import random
import corpus
import functools
import label_pages
import wheel_common as common
from collections import Counter
from collections import defaultdict

DEALS = 200
FORMS = {
    "raw": None,
    "as written": (),
    "without noise": ("noise",),
    "without letters": ("noise", "letters"),
    "careful": ("noise", "letters", "careful"),
    "loose": ("noise", "letters", "loose"),
    "standing": ("noise", "letters", "standing"),
    "bucket": ("noise", "letters", "bucket"),
}
HANDS = ("1", "2", "3", "4", "5")
FAR = 6
INSET_IN_DEALS = 2

Word = tuple[str, ...]
Pages = dict[str, list[list[Word]]]


def main() -> None:
    wanted = [form for form in sys.argv[1:] if form != "deals"] or list(FORMS)
    for form in [] if "deals" in sys.argv else wanted:
        hands = read(form)
        print(f"# form: {form}")
        for inset in (0, 2):
            print(f"## tall sign inside a bench counted as {inset} curves")
            for hand in HANDS:
                pairs = pairs_of(hands[hand], inset)
                down, up = steps(pairs)
                print(f"  hand {hand}: words {sum(len(l) for p in hands[hand].values() for l in p)}, pairs {len(pairs)}, one down {down} ({down / max(len(pairs), 1):.1%}), one up {up} ({up / max(len(pairs), 1):.1%})")
            both = pairs_of(hands["2"], inset) + pairs_of(hands["3"], inset)
            print(f"  hands 2+3: pairs {len(both)}")
            print("  count after count, hands 2+3 (times more often than after any word):")
            for line in after_table(both):
                print("    " + line)
        print()

    form = wanted[0]
    hands = read(form)
    rng = random.Random(1957)
    inset = INSET_IN_DEALS
    print(f"# deals, form {wanted[0]}, tall sign inside a bench counted as {inset}")
    for hand in ("1", "2", "3", "5"):
        pages = hands[hand]
        pairs = pairs_of(pages, inset)
        down, up = steps(pairs)
        d3, u3 = triples(pages, inset)
        print(f"  hand {hand}: one down {down}, one up {up}; three neighbours down {d3}, up {u3}; strict rule fits {fits(pairs) / len(pairs):.1%}")
        for label, deal in (("line", in_line), ("seam", seam), ("place", by_place), ("both", seam_and_place)):
            downs, ups, d3s, u3s, rule, lower = [], [], [], [], [], 0
            for _ in range(DEALS):
                dealt = deal(pages, rng)
                found = pairs_of(dealt, inset)
                d, u = steps(found)
                downs.append(d)
                ups.append(u)
                t = triples(dealt, inset)
                d3s.append(t[0])
                u3s.append(t[1])
                rule.append(fits(found) / len(found))
                lower += u <= up
            print(f"    {label:<6} one down {mean(downs):7.1f}, one up {mean(ups):7.1f} (deals with as few ups as the text: {lower} of {DEALS}); three down {mean(d3s):6.1f}, up {mean(u3s):6.1f}; strict rule {mean(rule):.1%}")


def read(form: str) -> dict[str, Pages]:
    """
    The paragraph text of every hand as pages of lines of words.
    """
    hands: dict[str, Pages] = {hand: defaultdict(list) for hand in HANDS}
    if FORMS[form] is None:
        for page in label_pages.read().values():
            if page.hand not in hands:
                continue

            for line in page.lines:
                if line.kind.startswith("P") and line.words:
                    hands[page.hand][page.name].append(list(line.words))
        return hands

    lines: dict[tuple[str, str, str], list[Word]] = {}
    for token in corpus.tokens():
        if token.kind != "P" or token.hand not in hands:
            continue

        lines.setdefault((token.hand, token.page, token.locus), []).extend(corpus.words_of(token, FORMS[form]))
    for (hand, page, _), words in lines.items():
        if words:
            hands[hand][page].append(words)
    return hands


def pairs_of(pages: Pages, inset: int) -> list[tuple[int, int]]:
    out = []
    for lines in pages.values():
        for line in lines:
            counts = [count_of(word, inset) for word in line]
            out += list(zip(counts, counts[1:]))
    return out


@functools.lru_cache(maxsize=None)
def count_of(word: Word, inset: int) -> int:
    return common.curves(word, 2, inset)


def steps(pairs: list[tuple[int, int]]) -> tuple[int, int]:
    return sum(b - a == -1 for a, b in pairs), sum(b - a == 1 for a, b in pairs)


def triples(pages: Pages, inset: int) -> tuple[int, int]:
    """
    Three neighbours in a line that go down by one twice, and up by one twice.
    """
    down = up = 0
    for lines in pages.values():
        for line in lines:
            counts = [count_of(word, inset) for word in line]
            for a, b, c in zip(counts, counts[1:], counts[2:]):
                down += b - a == -1 and c - b == -1
                up += b - a == 1 and c - b == 1
    return down, up


def fits(pairs: list[tuple[int, int]]) -> int:
    """
    The strict rule: the same count, one fewer, or after a word with none three and more.
    """
    return sum(b == a or b == a - 1 or (a == 0 and b >= 3) for a, b in pairs)


def after_table(pairs: list[tuple[int, int]]) -> list[str]:
    cap = lambda count: min(count, 4)
    table = Counter((cap(a), cap(b)) for a, b in pairs)
    after = Counter(cap(b) for _, b in pairs)
    before = Counter(cap(a) for a, _ in pairs)
    total = len(pairs)
    lines = ["after\\next " + "".join(f"{b if b < 4 else '4+':>8}" for b in range(5)) + "   pairs"]
    for a in range(5):
        cells = "".join(f"{table[a, b] / before[a] / (after[b] / total):8.2f}" for b in range(5))
        lines.append(f"{a if a < 4 else '4+':>10} {cells}   {before[a]}")
    return lines


def in_line(pages: Pages, rng: random.Random) -> Pages:
    return {name: [rng.sample(line, len(line)) for line in lines] for name, lines in pages.items()}


def seam(pages: Pages, rng: random.Random) -> Pages:
    return dealt_by(pages, rng, lambda word, place, length: (word[0], word[-1]))


def by_place(pages: Pages, rng: random.Random) -> Pages:
    return dealt_by(pages, rng, lambda word, place, length: place_of(place, length))


def seam_and_place(pages: Pages, rng: random.Random) -> Pages:
    return dealt_by(pages, rng, lambda word, place, length: (word[0], word[-1], place_of(place, length)))


def place_of(place: int, length: int) -> str:
    if place == length - 1 and length > 1:
        return "last"

    return str(min(place, FAR))


def dealt_by(pages: Pages, rng: random.Random, key) -> Pages:
    out = {}
    for name, lines in pages.items():
        pools = defaultdict(list)
        for line in lines:
            for place, word in enumerate(line):
                pools[key(word, place, len(line))].append(word)
        for pool in pools.values():
            rng.shuffle(pool)
        out[name] = [[pools[key(word, place, len(line))].pop() for place, word in enumerate(line)] for line in lines]
    return out


def mean(values: list[float]) -> float:
    return sum(values) / len(values)


if __name__ == "__main__":
    main()
