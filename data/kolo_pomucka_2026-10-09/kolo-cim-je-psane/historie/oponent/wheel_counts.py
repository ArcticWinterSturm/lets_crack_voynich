"""
The numbers of the searcher's logical claims about the wheel of f57v counted again, and four of her "it is not
there" read against chance (opponent of the part "history", 9 Oct 2026).

Question   (1) Do the counts of claims 10 to 13 come out of our reading of the wheel? (2) Is a second row of the
           same stock of signs really missing: which signs of the row of seventeen stand alone in ring 4, and
           how many would stand there if ring 4 drew its single signs from running text or from the marks of
           rings 1 and 3? (3) Groups of marks and the word after them: how often does the word start with the
           first mark, end in one of the marks, or both, against the same words dealt to the groups again?
           (4) Pairs of marks as two places of the row: do their steps repeat more than chance gives? (5) The
           row read against itself backwards (a reversed-alphabet key needs one row only): which signs face
           each other, and how often would k face t in a row in random order?
Measure    (2) the number of different signs of the row among the single signs of a ring. (3) counts of groups.
           (4) the number of different steps among the pairs whose two signs each stand once in the row.
           (5) whether two given signs stand at places i and 18 - i.
Null       (2) as many single glyphs as ring 4 has single signs, drawn from the glyphs of the text of
           paragraphs of hand 1 (the hand of the wheel), and from the pooled marks of rings 1 and 3.
           (3) the words that follow the groups dealt to the groups again, DEALS times. (4) and (5) the
           seventeen places of the row in random order, DEALS times.
Control    (2) planted: a ring that carries every sign of the row once and fills the rest from the text gives
           all of them; shuffled is the null itself. (3) planted: PLANTED of the dealt words replaced by a
           word made of the group's own marks round a core, how often the count then passes the 95 % point of
           the null. (4) planted: every pair at one step gives one step; the null is the shuffled case.
Small      The wheel has 21 groups of marks and 6 usable pairs: section 3 prints what number of dressed groups
           the test can tell from none, section 4 prints that six pairs cannot tell one setting from several.
Merged     Nothing is merged; glyphs as the corpus cuts them, a numbered sign is one glyph.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg
                python <this folder>/wheel_counts.py > <this folder>/wheel_counts_run.txt
"""

from __future__ import annotations

import re
import random
import corpus
import wheel_material as material
from pathlib import Path
from itertools import combinations
from collections import Counter

DEALS = 20000
PLANTED = (1, 2, 3, 5)
SEED = 20261009
TRANSLITERATION = Path("ZL3b-n.txt")
HAND_OF_WHEEL = "1"
CORES = ("kee", "ke", "k", "te", "che", "a")

Glyphs = tuple[str, ...]


def main() -> None:
    rings = material.rings()
    rng = random.Random(SEED)

    counts_of_items(rings)
    row = the_row(rings)
    row_signs_in_the_book(row)
    stock_of_ring_four(rings, row, rng)
    groups_and_words(rings, rng)
    steps_of_pairs(rings, row, rng)
    row_against_itself(row, rings, rng)


def counts_of_items(rings: dict[str, list[material.Item]]) -> None:
    print("1. ITEMS OF THE RINGS (claim 10: 185 = 51 + 68 + 31 + 35; 55 words, 107 single signs, 4 marks of two, 19 numbered)")
    total = Counter()

    for name in material.RINGS:
        kinds = Counter(material.kind_of(name, text) for text, _, _ in rings[name])
        total += kinds
        print(f"  {name}: {len(rings[name]):3d} items  " + ", ".join(f"{count} {kind}" for kind, count in sorted(kinds.items())))

    print(f"  all rings: {sum(total.values())} items  " + ", ".join(f"{count} {kind}" for kind, count in sorted(total.items())))
    words = material.wheel_word_tokens()
    print(f"  words of the wheel with the centre and the word outside: {len(words)} written, {len(set(words))} different")
    latin = [text for name in material.RINGS for text, _, _ in rings[name] if re.search(r"[A-Z0-9]", material.NUMBERED.sub("", text))]
    print(f"  items with a capital letter or a digit in our reading, numbered signs aside: {latin or 'none'}")


def the_row(rings: dict[str, list[material.Item]]) -> list[str]:
    print("\n2. THE ROW OF SEVENTEEN (claims 11 and 12)")
    texts = [material.shown(text) for text, _, _ in rings[material.ROW]]
    quarters = [texts[first : first + material.QUARTER] for first in range(0, len(texts), material.QUARTER)]

    for number, quarter in enumerate(quarters, start=1):
        print(f"  quarter {number}: " + " ".join(f"{sign:>5s}" for sign in quarter))

    differing = [place + 1 for place in range(material.QUARTER) if len({quarter[place] for quarter in quarters}) > 1]
    row = quarters[0]
    repeated = {sign: [place + 1 for place, other in enumerate(row) if other == sign] for sign in row if row.count(sign) > 1}
    print(f"  places where the quarters differ: {differing}")
    print(f"  different signs in one quarter as transcribed: {len(set(row))} of {len(row)} places; a sign standing twice: {repeated or 'none'}")
    print("  (the twelfth place is transcribed r like the fourth; RemoteFox reads it as another sign, f57v_reading.DOUBTED)")

    return row


def row_signs_in_the_book(row: list[str]) -> None:
    print("\n3. HOW OFTEN THE BOOK WITHOUT f57v WRITES EACH SIGN OF THE ROW (claim 12: five places are signs the book does not write)")
    glyphs = Counter(glyph for token in corpus.tokens() if token.page != material.WHEEL for glyph in corpus.glyphs_of(token.written, False))
    numbered = Counter()

    for raw in TRANSLITERATION.read_text(encoding="latin-1").splitlines():
        if raw.startswith("<") and not raw.startswith(f"<{material.WHEEL}"):
            numbered += Counter(re.findall(r"@(\d+);", raw))

    for place, sign in enumerate(row, start=1):
        parts = ["169", "v"] if sign == "169v" else ["f", "p"] if sign == "f" else [sign]
        told = ", ".join(f"{part} {numbered[part] if part.isdigit() else glyphs[part]}" for part in parts)
        print(f"  place {place:2d}  {sign:5s}  {told}")

    print(f"  for comparison p {glyphs['p']}, s {glyphs['s']}, a {glyphs['a']}, e {glyphs['e']}, ch {glyphs['ch']}, sh {glyphs['sh']}, q {glyphs['q']}, n {glyphs['n']}")


def stock_of_ring_four(rings: dict[str, list[material.Item]], row: list[str], rng: random.Random) -> None:
    print("\n4. IS A SECOND ROW OF THE SAME STOCK MISSING? SINGLE SIGNS OF THE OTHER RINGS AGAINST THE ROW (claim 11)")
    stock = signs_of(row)
    print(f"  different signs of the row, 169 and v taken apart, f and p as two: {len(stock)}: {' '.join(sorted(stock))}")
    alone = {name: [glyph for text, _, _ in rings[name] if material.kind_of(name, text) != "word" for glyph in material.glyphs_of(text)] for name in ("prstenec1", "prstenec3", "prstenec4")}

    for name, signs in alone.items():
        held = sorted(stock & set(signs))
        outside = sorted(set(signs) - stock)
        print(f"  {name}: {len(signs)} glyphs standing as marks; of the row {len(held)}: {' '.join(held)}; not of the row: {' '.join(outside) or 'none'}")

    only_four = sorted((stock & set(alone["prstenec4"])) - set(alone["prstenec1"]) - set(alone["prstenec3"]))
    print(f"  signs of the row that stand alone in ring 4 and never as a mark in rings 1 and 3: {' '.join(only_four)}")

    size = len(alone["prstenec4"])
    seen = len(stock & set(alone["prstenec4"]))
    text = [glyph for token in corpus.tokens() if token.page != material.WHEEL and token.kind == "P" and token.hand == HAND_OF_WHEEL and token.noise != "unreadable" for glyph in corpus.glyphs_of(token.written, False)]
    marks = alone["prstenec1"] + alone["prstenec3"]

    for label, pool in (("glyphs of the text of paragraphs of hand 1", text), ("marks of rings 1 and 3 pooled", marks), ("signs of the row itself, each as likely as any other", sorted(stock))):
        covered = sorted(len(stock & set(rng.choices(pool, k=size))) for _ in range(DEALS))
        print(f"  null, {size} glyphs drawn from the {label} ({len(pool)}): signs of the row covered 5 % {covered[DEALS // 20]}, median {covered[DEALS // 2]}, 95 % {covered[DEALS * 19 // 20]}, most {covered[-1]}; ring 4 has {seen}; as many or more in {sum(count >= seen for count in covered) / DEALS:.4f} of the draws")

    planted = sorted(len(stock & set(sorted(stock) + rng.choices(text, k=size - len(stock)))) for _ in range(200))
    print(f"  planted, every sign of the row once and the rest from the text: covered {planted[0]} to {planted[-1]} of {len(stock)}")


def groups_and_words(rings: dict[str, list[material.Item]], rng: random.Random) -> None:
    print("\n5. GROUPS OF MARKS AND THE WORD AFTER THEM (claim 13: two groups of 21)")
    groups = []

    for name in material.TEXT_RINGS:
        for _, marks, after in material.mark_groups(name, rings[name]):
            glyphs = tuple(glyph for mark in marks for glyph in material.glyphs_of(mark))
            word = material.glyphs_of(after) if after else ()
            groups.append((name, glyphs, word))
            print(f"  {name}  {' '.join(glyphs):8s} {''.join(word) or '(end of ring)':10s} {told(glyphs, word)}")

    with_word = [(glyphs, word) for _, glyphs, word in groups if word]
    seen = tally([glyphs for glyphs, _ in with_word], [word for _, word in with_word])
    print(f"  groups {len(groups)}, with a word after them {len(with_word)}; starts with the first mark {seen[0]}, ends in one of the marks {seen[1]}, both {seen[2]}, starts with the first mark and ends in all the marks of a group of two and more {seen[3]}")

    marks = [glyphs for glyphs, _ in with_word]
    words = [word for _, word in with_word]
    dealt = [tally(marks, rng.sample(words, len(words))) for _ in range(DEALS)]

    for place, label in enumerate(("starts with the first mark", "ends in one of the marks", "both", "starts with the first mark and ends in all the marks (groups of two and more)")):
        spread = Counter(deal[place] for deal in dealt)
        print(f"  null, the {len(words)} words dealt again: {label}: " + ", ".join(f"{count}: {spread[count] / DEALS:.3f}" for count in sorted(spread)) + f"; as many as seen ({seen[place]}) or more {sum(deal[place] >= seen[place] for deal in dealt) / DEALS:.4f}")

    limit = sorted(deal[2] for deal in dealt)[DEALS * 19 // 20]
    strict_limit = sorted(deal[3] for deal in dealt)[DEALS * 19 // 20]
    print(f"  what the test can tell: the 95 % point under the null is {limit} for 'both' and {strict_limit} for 'ends in all the marks'")
    pairs = [place for place, glyphs in enumerate(marks) if len(glyphs) == 2]

    for planted in PLANTED:
        passed, strictly = 0, 0

        for _ in range(2000):
            shuffled = rng.sample(words, len(words))
            for place in rng.sample(pairs, planted):
                shuffled[place] = (marks[place][0],) + corpus.glyphs_of(rng.choice(CORES), False) + marks[place]
            seen_here = tally(marks, shuffled)
            passed += seen_here[2] > limit
            strictly += seen_here[3] > strict_limit

        print(f"  planted, {planted} of the {len(pairs)} words after a pair of marks made of the pair round a core (o d: o + core + od): passes the 95 % point of 'both' in {passed / 2000:.3f} of the deals, of 'ends in all the marks' in {strictly / 2000:.3f}")


def told(glyphs: Glyphs, word: Glyphs) -> str:
    starts = bool(word) and word[0] == glyphs[0]
    ends = bool(word) and word[-1] in glyphs

    return ("starts with the first mark" if starts else "") + (", " if starts and ends else "") + ("ends in one of the marks" if ends else "")


def tally(marks: list[Glyphs], words: list[Glyphs]) -> tuple[int, int, int, int]:
    """
    How many words start with the first mark of their group, end in one of its marks, do both, and (the measure
    of the page, I68) start with the first mark and end in all the marks of a group of two and more, in any order.
    """
    starts = [word[0] == glyphs[0] for glyphs, word in zip(marks, words)]
    ends = [word[-1] in glyphs for glyphs, word in zip(marks, words)]
    dressed = [len(glyphs) > 1 and word[0] == glyphs[0] and sorted(word[-len(glyphs) :]) == sorted(glyphs) for glyphs, word in zip(marks, words)]

    return sum(starts), sum(ends), sum(start and end for start, end in zip(starts, ends)), sum(dressed)


def steps_of_pairs(rings: dict[str, list[material.Item]], row: list[str], rng: random.Random) -> None:
    print("\n6. PAIRS OF MARKS AS TWO PLACES OF THE ROW (claim 11: 'it is not one setting')")
    places = places_of(row)
    pairs = []

    for name in material.TEXT_RINGS:
        for _, marks, after in material.mark_groups(name, rings[name]):
            glyphs = tuple(glyph for mark in marks for glyph in material.glyphs_of(mark))
            if len(glyphs) != 2:
                continue

            first, second = (places.get(glyph, []) for glyph in glyphs)
            steps = sorted({(there - here) % material.QUARTER for here in first for there in second})
            print(f"  {name}  {' '.join(glyphs):6s}  steps {steps or 'none: a sign is not in the row'}")
            if len(first) == 1 and len(second) == 1:
                pairs.append(glyphs)

    usable = sorted(set(pairs))
    seen = len({step_of(pair, places) for pair in usable})
    print(f"  different pairs whose two signs each stand once in the row: {len(usable)}: {', '.join(' '.join(pair) for pair in usable)}; different steps among them {seen}")
    signs = sorted({glyph for pair in usable for glyph in pair})
    different = []

    for _ in range(DEALS):
        order = rng.sample(range(1, material.QUARTER + 1), len(signs))
        dealt = {sign: [place] for sign, place in zip(signs, order)}
        different.append(len({step_of(pair, dealt) for pair in usable}))

    spread = Counter(different)
    print("  null, the signs of the pairs at random places of the row: different steps " + ", ".join(f"{count}: {spread[count] / DEALS:.3f}" for count in sorted(spread)) + f"; as few as seen ({seen}) or fewer {sum(count <= seen for count in different) / DEALS:.3f}")
    print(f"  one setting for all pairs would give 1 step; the null gives 1 step in {spread[1] / DEALS:.5f} of the deals")
    print("  what six pairs cannot tell: a setting changed every few words (Alberti's capital letter, the number of the curia's disc) gives a different step for every pair, as the null does")


def step_of(pair: Glyphs, places: dict[str, list[int]]) -> int:
    return (places[pair[1]][0] - places[pair[0]][0]) % material.QUARTER


def row_against_itself(row: list[str], rings: dict[str, list[material.Item]], rng: random.Random) -> None:
    print("\n7. THE ROW READ AGAINST ITSELF BACKWARDS (a reversed-alphabet key needs one row: Mantua 1401, Meister 1906 p. 18)")
    size = len(row)
    middle = size // 2 + 1

    for place in range(1, middle):
        print(f"  place {place:2d} {row[place - 1]:5s} faces place {size + 1 - place:2d} {row[size - place]:5s}")

    print(f"  place {middle:2d} {row[middle - 1]} faces itself; the quarters differ at places {[place + 1 for place in range(size) if len({material.shown(text) for text, _, _ in rings[material.ROW][place::size]}) > 1]}")
    facing = {frozenset((row[place - 1].rstrip('v') or 'v', row[size - place].rstrip('v') or 'v')) for place in range(1, middle)}
    pairs = set()

    for name in material.TEXT_RINGS:
        for _, marks, _ in material.mark_groups(name, rings[name]):
            glyphs = tuple(glyph for mark in marks for glyph in material.glyphs_of(mark))
            if len(glyphs) == 2:
                pairs.add(frozenset(glyphs))

    print(f"  pairs of marks of rings 1 and 3 that are two signs facing each other: {[' '.join(sorted(pair)) for pair in pairs if pair in facing] or 'none'} of {len(pairs)} different pairs")
    hits = sum(1 for _ in range(DEALS) if sum(rng.sample(range(1, size + 1), 2)) == size + 1)
    print(f"  null, two given signs at random places of the row: facing each other in {hits / DEALS:.4f} of the deals (exactly {size // 2} of {size * (size - 1) // 2} pairs of places = {size // 2 / (size * (size - 1) // 2):.4f})")
    print(f"  the one place where the quarters differ is the middle one: chance 1 of {size} = {1 / size:.4f} for a place taken at random")
    print("  seen before it was counted (k at 7, t at 11, f or p at 9): an observation after the fact, not a test")


def signs_of(row: list[str]) -> set[str]:
    out = set()

    for sign in row:
        out |= {"169", "v"} if sign == "169v" else {"f", "p"} if sign == "f" else {sign}

    return out


def places_of(row: list[str]) -> dict[str, list[int]]:
    places: dict[str, list[int]] = {}

    for place, sign in enumerate(row, start=1):
        for glyph in ("169", "v") if sign == "169v" else ("f", "p") if sign == "f" else (sign,):
            places.setdefault(glyph, []).append(place)

    return places


if __name__ == "__main__":
    main()
