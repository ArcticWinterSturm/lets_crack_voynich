"""
The opponent's second pass over the four candidates of the direction "frame and fill": what the first pass
(o2_candidates.py) left open. Nothing here is a test; the controls are a few hundred deals, only to say "the
real wheel k, dealt ones usually so many".

K1  the same group of marks standing twice on the wheel and the words after it; the words of the wheel that
    are shaped as a dressed pair and the marks that really stand before them (reading back); the searcher's
    two sentences about the book looked up
K2  what stands in ring 4 under every place of the row, not only under the numbered ones; the words of the
    column of f66r made whole from one place; four places of the row picked any way instead of the four
    numbered ones; ring 4 dealt anew with the doubt carried by the dealt sign (in o2 the doubt stayed on
    the place, so every dealt wheel had an r under 170)
K3  what the mark o gives in each quarter, and how often a word with k falls after a group with o
K4  the gallows f and p of the wheel with the centre, every order of the six of ring 1, and the order of f
    and p in the lines of f66r

Nothing is merged; glyphs are those of olib.GLYPHS.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""

from __future__ import annotations

import re
import olib
import random
import f57v_virtual_wheel as virtual
from math import comb
from pathlib import Path
from q_marker import read_lines
from itertools import combinations
from collections import Counter
from collections import defaultdict

DEALS = 400
SEED = 20261009
FREE = {"a", "o"}
NUMBERED = (9, 12, 13, 16)
LINE_START = ("y", "d", "s", "t", "p", "k", "f")
SHAPES = {
    "o + gallows … od (the searcher's shape)": re.compile(r"^o[ktpf]\w*od$"),
    "l + gallows … ol (the searcher's shape)": re.compile(r"^l[ktpf]\w*ol$"),
    "d + gallows … od (the searcher's shape)": re.compile(r"^d[ktpf]\w*od$"),
    "d … od, any fill": re.compile(r"^d\w+od$"),
}
Sign = tuple[str, float, float]


def main() -> None:
    wheel = olib.new_wheel()
    rng = random.Random(SEED)
    dressing(wheel)
    under_places(wheel, rng)
    mark_o(wheel)
    halves(wheel)


def dressing(wheel: virtual.Wheel) -> None:
    print("== K1 ==")
    rings = olib.marked_words(wheel)
    after = defaultdict(list)
    for example in rings:
        after[example.marks].append(f"{example.word} (ring {example.ring}, Q{example.quarter}, {example.angle:.0f}°)")
    print("the same group of marks standing twice, and the word after it:")
    for marks, words in after.items():
        if len(words) > 1:
            print(f"  ({' '.join(marks)}): " + "; ".join(words))
    print()

    print("words of rings 1, 3 and 4 shaped as a dressed pair (first glyph X, last two o + C, X is o or C), and what stands before them:")
    for name in ("prstenec3", "prstenec1", "prstenec4"):
        before: list[str] = []
        for item in wheel.standing(name):
            glyphs = olib.glyphs(item.text)
            if olib.is_mark(item.text) and name != "prstenec4":
                before.append(item.text)
                continue

            if len(glyphs) >= 3 and glyphs[-2] == "o" and glyphs[0] in ("o", glyphs[-1]) and glyphs[-1] != "o":
                read_back = ("o", glyphs[-1]) if glyphs[0] == "o" else (glyphs[-1], "o")
                print(f"  {name} {item.text:<10} reads back as the marks ({' '.join(read_back)}); before it stand: {' '.join(before) or 'no marks'}")
            before = []
    print()

    lines = read_lines(Path("ZL3b-n.txt"))
    print("the searcher's sentences about the book (words with ? dropped):")
    for said, shape in SHAPES.items():
        found = [(word, line.locus_type[:1], line.language or "-") for line in lines for word in line.words if "?" not in word and shape.match(word)]
        where = Counter(f"{kind} {form}" for _, kind, form in found)
        paragraphs = sum(times for place, times in where.items() if place.startswith("P"))
        print(f"  {said:<42} {len(found):>3} words, in paragraphs {paragraphs}; {dict(where.most_common())}")
        if len(found) <= 10:
            print(f"  {'':<42} {' '.join(word for word, _, _ in found)}")
    print()


def under_places(wheel: virtual.Wheel, rng: random.Random) -> None:
    print("== K2 ==")
    row = [(olib.plain(item.text) + ("'" if item.doubted else ""), item.middle) for item in wheel.standing(olib.ROW)]
    inner = [(item.shown, item.start, item.end) for item in wheel.standing(olib.INNER)]
    plain = [word for word, _ in olib.T1 if not word.startswith("q")]
    words = [word for word, _ in olib.T1]

    print("single signs and ar of ring 4 strictly under each place of the row, by quarter (r? is the doubted sign), and the words of the column whole from that place")
    print("(whole: every glyph but a, o and a final y is among the glyphs under the place, at least two such glyphs)")
    for place in range(17):
        cells = [" ".join(under(inner, row[place + 17 * quarter][1])) or "·" for quarter in range(4)]
        letters = letters_under(inner, row, place)
        made = [word for word in words if whole(word, letters)]
        print(f"  {place + 1:>2} {row[place][0]:<5} {' | '.join(f'{cell:<3}' for cell in cells)}   {' '.join(sorted(letters)) or '-':<10} {' '.join(made)}")
    print()

    for said, reading in (("as the searcher reads (r? is r, hooks as transliterated)", {}), ("r? left out", {"doubted": None}), ("r? left out, the five hooks all s", {"doubted": None, "hooks": "s"}), ("r? left out, the five hooks all r", {"doubted": None, "hooks": "r"})):
        print(said)
        tell(inner, row, plain, words, reading)
        print()

    print("the numbered sign that gives a word, and the signs that stand beside the word on the leaf:")
    for place in NUMBERED:
        letters = letters_under(inner, row, place)
        for word, signs in olib.T1:
            if whole(word, letters):
                print(f"  {row[place][0]:<4} gives {word:<6} beside it on the leaf: {' '.join(signs):<8} {'the number is there' if row[place][0] in signs else 'the number is not there'}")
    print()

    under_numbers = set().union(*(letters_under(inner, row, place, with_ar=False) for place in NUMBERED))
    print("signs written extra before the first word of a line (y d s, and t p; at the head of a paragraph k f) that stand under a numbered sign: " + " ".join(f"{sign}:{'yes' if sign in under_numbers else 'no'}" for sign in LINE_START))
    print()

    counts = {"first": Counter(), "whole, numbered": Counter(), "whole, any place": Counter(), "y d s": Counter()}
    for _ in range(DEALS):
        dealt = dealt_anew(inner, rng)
        single = set().union(*(letters_under(dealt, row, place, with_ar=False) for place in NUMBERED))
        counts["first"][sum(1 for word in plain if olib.glyphs(word)[0] in single)] += 1
        counts["whole, numbered"][len(whole_from(dealt, row, words, NUMBERED))] += 1
        counts["whole, any place"][len(whole_from(dealt, row, words, range(17)))] += 1
        counts["y d s"][len({"y", "d", "s"} & single)] += 1
    print(f"ring 4 dealt anew among its places, the doubted sign dealt with the rest and read r ({DEALS} deals), count -> deals:")
    for name, found in counts.items():
        print(f"  {name:<17} {dict(sorted(found.items()))}")
    print()


def tell(inner: list[Sign], row: list[tuple[str, float]], plain: list[str], words: list[str], reading: dict[str, str | None]) -> None:
    """
    Prints, for one reading of the doubted signs, what the four numbered places give and what four places of
    the row picked any other way give.
    """
    single = set().union(*(letters_under(inner, row, place, with_ar=False, **reading) for place in NUMBERED))
    first = [word for word in plain if olib.glyphs(word)[0] in single]
    numbered = whole_from(inner, row, words, NUMBERED, **reading)
    others = whole_from(inner, row, words, [place for place in range(17) if place not in NUMBERED], **reading)
    print(f"  under the four numbered signs: {' '.join(sorted(single))}; first glyph of the {len(plain)} words not on q among them: {len(first)}; missing: {' '.join(word for word in plain if word not in first) or '-'}")
    print(f"  whole from one numbered place: {len(numbered)} of {len(words)}: {' '.join(numbered)}")
    print(f"  whole from one of the thirteen other places: {len(others)} of {len(words)}: {' '.join(others)}")

    firsts, wholes = Counter(), Counter()
    for places in combinations(range(17), 4):
        picked = set().union(*(letters_under(inner, row, place, with_ar=False, **reading) for place in places))
        firsts[sum(1 for word in plain if olib.glyphs(word)[0] in picked)] += 1
        wholes[len(whole_from(inner, row, words, places, **reading))] += 1
    total = comb(17, 4)
    print(f"  any four places of the row ({total} ways): first glyph among them -> ways {dict(sorted(firsts.items()))}; as many as the numbered or more: {sum(times for count, times in firsts.items() if count >= len(first))}")
    print(f"  any four places of the row: words whole from one of them -> ways {dict(sorted(wholes.items()))}; as many as the numbered or more: {sum(times for count, times in wholes.items() if count >= len(numbered))}")


def under(inner: list[Sign], angle: float) -> list[str]:
    """
    The single signs and ar of ring 4 whose ink covers an angle.
    """
    return [text for text, start, end in inner if (angle - start) % 360 <= (end - start) % 360 and (len(olib.glyphs(text.rstrip("?"))) == 1 or text == "ar")]


def letters_under(inner: list[Sign], row: list[tuple[str, float]], place: int, doubted: str | None = "r", hooks: str | None = None, with_ar: bool = True) -> set[str]:
    """
    The glyphs that stand under one place of the row over the four quarters.

    Args:
        inner: The items of ring 4 with their angles; the doubted sign is written r?.
        row: The 68 signs of the row with the angles of their middles.
        place: The place of the row, 0 to 16.
        doubted: What the doubted sign is read as; None leaves it out.
        hooks: When given, every undoubted single r or s is read as this letter (they are one shape).
        with_ar: Whether the item ar gives its two glyphs; without it only single signs count.

    Returns:
        The set of glyphs.
    """
    found: set[str] = set()
    for quarter in range(4):
        for text in under(inner, row[place + 17 * quarter][1]):
            if text == "ar" and not with_ar:
                continue

            if text.endswith("?"):
                text = doubted or ""
            elif hooks and text in ("r", "s"):
                text = hooks
            found.update(olib.glyphs(text))
    return found


def whole(word: str, letters: set[str]) -> bool:
    glyphs = olib.glyphs(word)
    if glyphs[-1] == "y":
        glyphs = glyphs[:-1]
    rest = [glyph for glyph in glyphs if glyph not in FREE]
    return len(rest) >= 2 and all(glyph in letters for glyph in rest)


def whole_from(inner: list[Sign], row: list[tuple[str, float]], words: list[str], places, **reading: str | None) -> list[str]:
    sets = [letters_under(inner, row, place, **reading) for place in places]
    return [word for word in words if any(whole(word, letters) for letters in sets)]


def dealt_anew(inner: list[Sign], rng: random.Random) -> list[Sign]:
    texts = [text for text, _, _ in inner]
    rng.shuffle(texts)
    return [(text, start, end) for text, (_, start, end) in zip(texts, inner)]


def mark_o(wheel: virtual.Wheel) -> None:
    print("== K3 ==")
    row = wheel.standing(olib.ROW)
    rings = olib.marked_words(wheel)
    with_o = [example for example in rings if "o" in example.marks]
    print("words after a group with the mark o: " + " ".join(example.word for example in with_o))
    for quarter in range(4):
        strict = olib.under(wheel, row[17 * quarter].middle, loose=False)
        loose = olib.under(wheel, row[17 * quarter].middle)
        print(f"  under the o of the row in Q{quarter + 1}: strictly {' '.join(strict) or '·'}, within 3 degrees {' '.join(loose) or '·'}")
    for glyph in ("k", "t", "s", "d", "l", "r", "y"):
        having = [example.word for example in rings if glyph in olib.glyphs(example.word)]
        after = [example.word for example in with_o if glyph in olib.glyphs(example.word)]
        chance = sum(comb(len(having), hits) * comb(len(rings) - len(having), len(with_o) - hits) for hits in range(len(after), len(with_o) + 1) if hits <= len(having)) / comb(len(rings), len(with_o))
        print(f"  {glyph}: in {len(having)} of the {len(rings)} words; after a group with o in {len(after)} of {len(with_o)}; so many or more when the words are dealt anew: {chance:.0%} of the deals")
    for said, signs in (("o", "o"), ("d", "d"), ("l", "l")):
        leaf = [word for word, group in olib.T1 if signs in group]
        print(f"  T1, sign {said}: {' '.join(leaf)}; with k: {sum(1 for word in leaf if 'k' in olib.glyphs(word))}, with the glyph itself: {sum(1 for word in leaf if said in olib.glyphs(word))}")
    print()


def halves(wheel: virtual.Wheel) -> None:
    print("== K4 ==")
    bounds = olib.quarter_bounds(wheel)
    print("the centre as the virtual wheel has it: " + "; ".join(f"{text} heads to {heading:.1f}° (Q{olib.quarter_of(heading, bounds)})" for text, heading in virtual.SPOKES.items()))
    print("                                        " + "; ".join(f"{text} along {start:.1f}°-{end:.1f}° (Q{olib.quarter_of(start, bounds)} to Q{olib.quarter_of(end, bounds)})" for text, start, end, _ in virtual.drawing.ALONG))
    ring = [(item.text, olib.quarter_of(item.middle, bounds)) for item in wheel.standing("prstenec1") if any(glyph in ("f", "p") for glyph in olib.glyphs(item.text))]
    late = [quarter >= 3 for _, quarter in ring]
    fits = sum(1 for kinds in combinations(range(len(ring)), 2) if all((place in kinds) == late[place] for place in range(len(ring))))
    print(f"ring 1: {' '.join(f'{text} Q{quarter}' for text, quarter in ring)}; the two p put on any two of the six: {comb(len(ring), 2)} ways, {fits} of them agrees with the halves")
    print()

    print("f and p in the lines of f66r (benched ones too), paragraph by paragraph; | is the end of a line:")
    paragraph: list[str] = []
    for line in read_lines(Path("ZL3b-n.txt")):
        if line.page != "f66r" or not line.locus_type.startswith("P"):
            continue

        kinds = [glyph[-2] if len(glyph) == 3 else glyph for word in line.words for glyph in olib.glyphs(word) if glyph in ("f", "p", "cfh", "cph")]
        paragraph.append(" ".join(kinds) or "-")
        print(f"  line {line.number:>2} {line.locus_type:<4} {' '.join(kinds) or '-':<12} {' '.join(line.words)}")
    print()


if __name__ == "__main__":
    main()
