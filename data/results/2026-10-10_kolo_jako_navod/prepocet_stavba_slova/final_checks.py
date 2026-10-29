"""
Second count, part three: the counts made after the first agent's definitions were read, to compare like
with like, and three looks that extend the ledger.

1  The deal of the quarters with the distance taken both ways (|last - first|), as the first agent took it.
2  The walk o l d r without the condition that a tall sign follows the first glyph.
3  The texts of circles and rays of hand 4 of 16 words and more: the rise of a and the fall of e from the
   first to the last quarter of each, and which of them is as far apart as the wheel.
4  One body under two neighbouring places of the row in neighbouring words of the book (o + X then l + X ...).
5  Share of words with e and with a by quarter of the line (lines of eight words and more).

Text: label_pages.read(), raw EVA, f57v and f66r left out. Deals: DEALS, seed SEED.

Run from data/: PYTHONPATH=../scripts uv run --project .. python <this file> <wheel_items.json>
"""

from __future__ import annotations

import sys
import json
import random
import label_pages
from pathlib import Path
from lines import GLYPHS
from collections import Counter

MARKS = {
    "prstenec1": "[v] saly soeos [vs] [ar] okees [o] [d] soefchees [l] [m] sos okey defo [f] [o] rkedam [sh] ofol sar ddal yty [s] [y] daiir otey dshdy dkals oty pchchy [a] [r] opaiin dal karody [v] [r] okeey daram qokar okal okal [d] [o] [l] shkeal dydas [o] [k] sher saiin",
    "prstenec3": "daiin otey ofchey shes [o] [d] okeeod [l] [o] lkeeol dkedar [yf] aros [s] [y] chedaiin [k] eeety [x] deeodal [vo] tchor [sh] kedar dal [172] daiin aiin otal daro [v]",
}
CUTS = (304.3, 44.7, 134.1, 219.1)
ROW_PLACE = {"o": 1, "l": 2, "d": 3, "r": 4, "k": 7, "m": 8, "f": 9, "p": 9, "t": 11, "y": 15}
TALL = ("k", "t", "p", "f")
LEFT_OUT = ("f57v", "f66r")
DEALS = 20000
SEED = 20261012


def main() -> None:
    wheel = json.loads(Path(sys.argv[1]).read_text())
    words = [(name, item["shown"], item["middle"]) for name, reading in MARKS.items() for item, token in zip(wheel[name], reading.split()) if not token.startswith("[")]
    rng = random.Random(SEED)
    said_both_ways(words, rng)
    said_walk_without_tall(words, rng)
    pages = label_pages.read()
    said_circles(pages)
    said_same_body(pages, rng)
    said_quarters_of_lines(pages)


def said_both_ways(words: list[tuple[str, str, float]], rng: random.Random) -> None:
    print("## 1. the deal of the quarters, distance taken both ways")
    quarters = [max(range(4), key=lambda q: -((middle - CUTS[q]) % 360)) for _, _, middle in words]
    texts = [text for _, text, _ in words]
    for kind in "ea":
        seen = spread(texts, quarters, kind)
        one_way, both_ways = 0, 0
        for _ in range(DEALS):
            dealt = rng.sample(texts, len(texts))
            got = spread(dealt, quarters, kind)
            one_way += (got >= seen) if seen > 0 else (got <= seen)
            both_ways += abs(got) >= abs(seen) - 1e-9
        print(f"  words with {kind}: last quarter minus first {seen:+.3f}; dealt as far the same way {one_way} of {DEALS}, as far either way {both_ways} of {DEALS} (= {both_ways / 4:.1f} of 5000)")
    classes = Counter((glyphs(t)[0], glyphs(t)[-1]) for t in texts)
    free = sum(n for n in classes.values() if n > 1)
    print(f"  the deal that keeps the first and the last glyph of every place: {free} of {len(texts)} words have a place to move to; classes of two and more: {dict((a + '..' + b, n) for (a, b), n in classes.items() if n > 1)}")
    last = Counter()
    for (_, text, _), quarter in zip(words, quarters):
        last[(quarter, glyphs(text)[-1])] += 1
    for quarter in range(4):
        print(f"  quarter {quarter + 1}, last glyphs of the words: " + " ".join(f"{g} {n}" for (q, g), n in sorted(last.items(), key=lambda item: -item[1]) if q == quarter))


def spread(texts: list[str], quarters: list[int], kind: str) -> float:
    shares = []
    for q in (0, 3):
        here = [t for t, where in zip(texts, quarters) if where == q]
        shares.append(sum(kind in glyphs(t) for t in here) / len(here))
    return shares[1] - shares[0]


def said_walk_without_tall(words: list[tuple[str, str, float]], rng: random.Random) -> None:
    print("\n## 2. the walk: three neighbouring words of ring 3 led by three places of the row in a row")
    ring3 = [text for name, text, _ in words if name == "prstenec3"]
    for with_tall in (True, False):
        seen = longest(ring3, with_tall)
        hits = 0
        for _ in range(DEALS):
            hits += longest(rng.sample(ring3, len(ring3)), with_tall) >= 3
        print(f"  {'a tall sign must follow the first glyph' if with_tall else 'any second glyph'}: longest run as drawn {seen}; a run of three or more with the words of ring 3 dealt anew inside the ring in {hits} of {DEALS}")
    leads = Counter(glyphs(t)[0] for t in ring3)
    print("  first glyphs of the 18 words of ring 3:", dict(leads))


def longest(texts: list[str], with_tall: bool) -> int:
    best = 0
    for first in range(len(texts)):
        length = 0
        while first + length < len(texts) and lead(texts[first + length], with_tall) is not None and lead(texts[first + length], with_tall) == (lead(texts[first], with_tall) or 0) + length:
            length += 1
        best = max(best, length)
    return best


def lead(text: str, with_tall: bool) -> int | None:
    g = glyphs(text)
    if with_tall and (len(g) < 2 or g[1] not in TALL):
        return None

    return ROW_PLACE.get(g[0])


def said_circles(pages: dict) -> None:
    print("\n## 3. circles and rays of hand 4, texts of 16 words and more: last quarter minus first")
    found = []
    for page in pages.values():
        if page.hand != "4" or page.name in LEFT_OUT:
            continue

        for line in page.lines:
            if line.kind[0] in "CR" and len(line.words) >= 16:
                size = len(line.words) // 4
                shares = {kind: [sum(kind in w for w in line.words[q * size : (q + 1) * size]) / size for q in range(4)] for kind in "ea"}
                found.append((line.locus, len(line.words), shares["a"][3] - shares["a"][0], shares["e"][3] - shares["e"][0]))
    print(f"  {len(found)} texts; a rises by 0.76 or more in {sum(a >= 0.76 for _, _, a, _ in found)}, falls by 0.76 or more in {sum(a <= -0.76 for _, _, a, _ in found)}; e falls by 0.60 or more in {sum(e <= -0.60 for _, _, _, e in found)}, rises by 0.60 or more in {sum(e >= 0.60 for _, _, _, e in found)}; a rises and e falls that far at once in {sum(a >= 0.76 and e <= -0.60 for _, _, a, e in found)}")
    print("  the furthest in a:", "; ".join(f"{locus} ({size} words) a {a:+.2f} e {e:+.2f}" for locus, size, a, e in sorted(found, key=lambda item: -abs(item[2]))[:5]))
    print("  the furthest in e:", "; ".join(f"{locus} ({size} words) a {a:+.2f} e {e:+.2f}" for locus, size, a, e in sorted(found, key=lambda item: -abs(item[3]))[:5]))
    rising = sum(a > 0 for _, _, a, _ in found)
    falling = sum(e < 0 for _, _, _, e in found)
    print(f"  a higher in the last quarter than in the first in {rising} of {len(found)}, e lower in {falling} of {len(found)}, both in {sum(a > 0 and e < 0 for _, _, a, e in found)}")


def said_same_body(pages: dict, rng: random.Random) -> None:
    print("\n## 4. one body under two neighbouring places of the row, in neighbouring words (text of paragraphs, every hand)")
    rows = [(page.hand, line.locus, line.words) for page in pages.values() if page.name not in LEFT_OUT for line in page.lines if line.kind.startswith("P") and line.words]
    leaf = [(pages["f66r"].hand, line.locus, line.words) for line in pages["f66r"].lines if line.kind.startswith("P") and line.words]
    for a, b in (("o", "l"), ("l", "d"), ("d", "r"), ("l", "o"), ("o", "d"), ("o", "r")):
        found = same_body(rows, a, b)
        dealt = 0
        for _ in range(200):
            dealt += len(same_body([(hand, locus, rng.sample(words, len(words))) for hand, locus, words in rows], a, b))
        on_leaf = same_body(leaf, a, b)
        print(f"  {a} + body then {b} + the same body (body opens with a tall sign): {len(found)} places, with the words of every line in a new order {dealt / 200:.1f}; on f66r {len(on_leaf)}")
        if len(found) <= 40:
            print("     " + "; ".join(f"{said} ({locus}, hand {hand})" for hand, locus, said in found + on_leaf))
        if len(found) > 40:
            bodies = Counter(said.split()[0][1:] for _, _, said in found)
            print("     bodies: " + " ".join(f"{body} {n}" for body, n in bodies.most_common(12)))
            print("     by hand: " + " ".join(f"{hand}: {n}" for hand, n in Counter(hand for hand, _, _ in found).most_common()))


def same_body(rows: list, a: str, b: str) -> list[tuple[str, str, str]]:
    found = []
    for hand, locus, words in rows:
        for one, other in zip(words, words[1:]):
            if len(one) > 2 and one[0] == a and other[0] == b and one[1] in TALL and one[1:] == other[1:]:
                found.append((hand, locus, "".join(one) + " " + "".join(other)))
    return found


def said_quarters_of_lines(pages: dict) -> None:
    print("\n## 5. share of words with e and with a by quarter of the line, lines of eight words and more")
    for name, hands, kinds in (("hand 1", "1", "P"), ("hands 2+3", "23", "P"), ("hand 4 circles and rays", "4", "CR")):
        cells = {kind: [[0, 0] for _ in range(4)] for kind in "ea"}
        for page in pages.values():
            if page.hand not in hands or page.name in LEFT_OUT:
                continue

            for line in page.lines:
                if line.kind[0] not in kinds or len(line.words) < 8:
                    continue

                for n, word in enumerate(line.words):
                    quarter = min(3, 4 * n // len(line.words))
                    for kind in "ea":
                        cells[kind][quarter][0] += kind in word
                        cells[kind][quarter][1] += 1
        print(f"  {name}: " + "; ".join(f"with {kind}: " + " ".join(f"{hit / total:.0%}" for hit, total in cells[kind]) for kind in "ea"))


def glyphs(text: str) -> tuple[str, ...]:
    return tuple(GLYPHS.findall(text))


if __name__ == "__main__":
    main()
