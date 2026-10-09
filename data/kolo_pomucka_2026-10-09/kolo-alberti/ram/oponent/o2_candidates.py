"""
The four candidates of the direction "frame and fill" counted again by the opponent, each over every item
of the set it can be tried on, and one quick control each: the words dealt anew among the groups of marks
(or of signs), or the texts of a ring dealt anew among the places of that ring. The controls are a few
hundred deals, only to say "the real wheel k, shuffled ones usually so many"; nothing here is a test.

K1  dressing of a pair: the first mark in front, at the end o and the other mark
K2  the letters under the numbered signs of the row (169 to 172) in ring 4 and the words of the column of f66r
K3  the mark o gives the gallows k
K4  f or p by the half of the wheel

Nothing is merged; the doubted r of ring 4 (under the 170 of the second quarter) is kept apart where said.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""

from __future__ import annotations

import olib
import random
import f57v_virtual_wheel as virtual
from collections import Counter

DEALS = 400
SEED = 20261009
NUMBERED = ("169", "170", "171", "172")
WRITTEN = {"l", "r", "m", "d", "f", "s", "y", "k", "o", "t", "aiin", "ar", "dar"}
FILL = {"a", "o"}
CENTRE_GALLOWS = [("oparairdly", "p", 128.0), ("ocfhor okear", "cfh", 225.5)]


def main() -> None:
    wheel = olib.new_wheel()
    rng = random.Random(SEED)
    rings = olib.marked_words(wheel)
    dressing(rings, rng)
    under_numbers(wheel, rng)
    mark_o(wheel, rings, rng)
    halves(wheel, rng)


def dressing(rings: list[olib.MarkedWord], rng: random.Random) -> None:
    print("== K1: the first mark in front, at the end o + the other mark ==")
    fits = [example.word for example in rings if dressed(example.marks, example.word)]
    with_o = [f"({' '.join(example.marks)}) {example.word}" for example in rings if len(example.marks) == 2 and "o" in example.marks]
    print(f"T2: {len(fits)} of {len(rings)}: {' '.join(fits)}")
    print(f"    groups of two marks with o ({len(with_o)}): " + "; ".join(with_o))
    leaf = [word for word, signs in olib.T1 if dressed(signs, word)]
    print(f"T1: {len(leaf)} of {len(olib.T1)}: {' '.join(leaf) or '-'}")
    for said, same in (("glyph for glyph", exact), ("sh taken as s", loose_s)):
        between = [word for word, signs in olib.T1 if same(signs[0], olib.glyphs(word)[0]) and same(signs[-1], olib.glyphs(word)[-1])]
        print(f"T1, first sign in front and last sign at the end, {said}: {len(between)} of {len(olib.T1)}: {' '.join(between) or '-'}")

    words = [example.word for example in rings]
    dealt = Counter()
    for _ in range(DEALS):
        rng.shuffle(words)
        dealt[sum(1 for example, word in zip(rings, words) if dressed(example.marks, word))] += 1
    print(f"control, the 20 words dealt anew among the 20 groups ({DEALS} deals): fits -> deals {dict(sorted(dealt.items()))}")
    print()


def dressed(marks: tuple[str, ...], word: str) -> bool:
    glyphs = olib.glyphs(word)
    if len(marks) != 2 or "o" not in marks or len(glyphs) < 4:
        return False

    other = next((mark for mark in marks if mark != "o"), "o")
    return glyphs[0] == marks[0] and glyphs[-2:] == ["o", other]


def exact(sign: str, glyph: str) -> bool:
    return sign == glyph


def loose_s(sign: str, glyph: str) -> bool:
    return sign == glyph or (sign == "sh" and glyph == "s")


def under_numbers(wheel: virtual.Wheel, rng: random.Random) -> None:
    print("== K2: the letters of ring 4 under the numbered signs of the row and the column of f66r ==")
    plain = [word for word, _ in olib.T1 if not word.startswith("q")]
    for said, kept in (("as the searcher reads", {}), ("without the doubted r under 170", {"doubted": None}), ("the five hooks all s", {"hooks": "s"}), ("the five hooks all r", {"hooks": "r"}), ("hooks all s, doubted r out", {"hooks": "s", "doubted": None}), ("hooks all r, doubted r out", {"hooks": "r", "doubted": None})):
        sets = letters_under(wheel, **kept)
        single = set().union(*letters_under(wheel, whole=False, **kept).values())
        first = [word for word in plain if olib.glyphs(word)[0] in single]
        print(f"{said:<34} under 169 {show(sets['169'])} | 170 {show(sets['170'])} | 171 {show(sets['171'])} | 172 {show(sets['172'])}")
        print(f"{'':<34} first glyph among them: {len(first)} of {len(plain)}; missing: {' '.join(word for word in plain if word not in first) or '-'}")
        for name, free_y in (("a, o and a final y free", True), ("only a and o free", False)):
            made = [f"{word} ({number})" for word, _ in olib.T1 for number in NUMBERED if from_one_number(word, sets[number], free_y)]
            print(f"{'':<34} whole word from one number, {name}: {len({item.split()[0] for item in made})} of {len(olib.T1)}: {'; '.join(made) or '-'}")
    print()

    everywhere = {item.text for item in wheel.standing(olib.INNER) if len(olib.glyphs(item.text)) == 1}
    elsewhere = letters_under(wheel, whole=False, places=[place for place in range(17) if not wheel.standing(olib.ROW)[place].text.startswith("1")])
    not_numbered = set().union(*elsewhere.values())
    print(f"single signs and ar anywhere in ring 4: {show(everywhere)}: first glyph among them {sum(1 for word in plain if olib.glyphs(word)[0] in everywhere)} of {len(plain)}")
    print(f"under the thirteen signs of the row that are not numbered: {show(not_numbered)}: first glyph among them {sum(1 for word in plain if olib.glyphs(word)[0] in not_numbered)} of {len(plain)}; missing: {' '.join(word for word in plain if olib.glyphs(word)[0] not in not_numbered) or '-'}")
    print()

    counts = {"first": Counter(), "whole loose": Counter(), "whole strict": Counter(), "y d s": Counter()}
    for _ in range(DEALS):
        dealt = olib.shuffled_ring(wheel, olib.INNER, rng)
        sets = letters_under(dealt)
        single = set().union(*letters_under(dealt, whole=False).values())
        counts["first"][sum(1 for word in plain if olib.glyphs(word)[0] in single)] += 1
        counts["whole loose"][len({word for word, _ in olib.T1 for number in NUMBERED if from_one_number(word, sets[number], True)})] += 1
        counts["whole strict"][len({word for word, _ in olib.T1 for number in NUMBERED if from_one_number(word, sets[number], False)})] += 1
        counts["y d s"][len({"y", "d", "s"} & single)] += 1
    print(f"control, the 35 items of ring 4 dealt anew among their places ({DEALS} deals), count -> deals:")
    for name, found in counts.items():
        print(f"  {name:<13} {dict(sorted(found.items()))}")
    print()

    print("the middle with the sign (known as P2 and P6, nothing of the wheel in it):")
    for sign, middle in (("x", "ol"), ("sh", "al"), ("f", "al"), ("f", "ar"), ("y", "ar"), ("o", "ar"), ("d", "ar"), ("t", "al")):
        having = [word for word, signs in olib.T1 if sign in signs]
        print(f"  sign {sign:<3} with {middle}: {sum(1 for word in having if middle in word)} of {len(having)} ({' '.join(having)}); {middle} in the column: {' '.join(word for word, _ in olib.T1 if middle in word)}")
    groups = [signs for _, signs in olib.T1]
    words = [word for word, _ in olib.T1]
    seen = Counter()
    for _ in range(DEALS):
        rng.shuffle(groups)
        seen[own_middle(list(zip(words, groups)))] += 1
    print(f"  real column: a sign of three or more words whose words all share a pair of glyphs no other word has: {own_middle(olib.T1)}")
    print(f"  control, the groups of signs dealt anew among the words ({DEALS} deals): {dict(seen)}")
    print()


def letters_under(wheel: virtual.Wheel, doubted: str | None = "r", hooks: str | None = None, places: list[int] | None = None, whole: bool = True) -> dict[str, set[str]]:
    """
    For each numbered sign of the row (or, with places, for each of those places of the row) the glyphs of
    the single signs and of ar that stand strictly under it in ring 4, over the four quarters.

    Args:
        wheel: The wheel, as it stands.
        doubted: What the doubted sign of ring 4 is read as; None leaves it out.
        hooks: When given, every undoubted single r or s of ring 4 is read as this letter (they are one shape).
        places: Places of the row (0 to 16) to look under instead of the numbered ones.
        whole: Whether the item ar gives its glyphs too; without it only single signs are taken (a word
            cannot begin with the r of ar).

    Returns:
        The set of glyphs under each sign, by the name of the sign.
    """
    row = wheel.standing(olib.ROW)
    inner = wheel.standing(olib.INNER)
    wanted = places if places is not None else [place for place in range(17) if row[place].text.startswith("1")]
    found: dict[str, set[str]] = {olib.plain(row[place].text) + ("'" if place == 11 else ""): set() for place in wanted}
    for place in wanted:
        for quarter in range(4):
            sign = row[place + 17 * quarter]
            for item in inner:
                if not item.covers(sign.middle) or not (len(olib.glyphs(item.text)) == 1 or (whole and item.text == "ar")):
                    continue

                text = item.text
                if item.doubted:
                    text = doubted
                elif hooks and text in ("r", "s"):
                    text = hooks
                if text:
                    found[olib.plain(row[place].text) + ("'" if place == 11 else "")].update(olib.glyphs(text))
    return found


def from_one_number(word: str, letters: set[str], free_y: bool) -> bool:
    glyphs = olib.glyphs(word)
    if free_y and glyphs[-1] == "y":
        glyphs = glyphs[:-1]
    rest = [glyph for glyph in glyphs if glyph not in FILL]
    return len(rest) >= 2 and all(glyph in letters for glyph in rest)


def own_middle(column: list[tuple[str, tuple[str, ...]]]) -> str:
    signs = Counter(sign for _, group in column for sign in set(group))
    for sign, times in signs.items():
        if times < 3:
            continue

        having = [olib.glyphs(word) for word, group in column if sign in group]
        others = [olib.glyphs(word) for word, group in column if sign not in group]
        pairs = set(zip(having[0], having[0][1:]))
        for glyphs in having[1:]:
            pairs &= set(zip(glyphs, glyphs[1:]))
        own = [pair for pair in pairs if not any(pair in set(zip(glyphs, glyphs[1:])) for glyphs in others)]
        if own:
            return "yes"
    return "no"


def show(letters: set[str]) -> str:
    return "{" + " ".join(sorted(letters)) + "}"


def mark_o(wheel: virtual.Wheel, rings: list[olib.MarkedWord], rng: random.Random) -> None:
    print("== K3: a mark taken as a sign of the row gives the first written sign of ring 4 under it, clockwise from the start ==")
    row = wheel.standing(olib.ROW)
    gives = {}
    for place in range(17):
        sign = olib.plain(row[place].text)
        if sign in gives:
            print("(the twelfth place of the row, the doubted r, is left out: a mark r is taken as the fourth place)")
            continue

        for quarter in range(4):
            written = [text for text in olib.under(wheel, row[place + 17 * quarter].middle) if text in WRITTEN]
            if written:
                gives[sign] = (written[0], quarter + 1)
                break
    print("what each sign of the row gives: " + "  ".join(f"{sign}->{text} (Q{quarter})" for sign, (text, quarter) in gives.items()))
    whole = []
    for example in rings:
        mapped = [gives[mark][0] for mark in example.marks if mark in gives]
        got = [text for text in mapped if all(glyph in olib.glyphs(example.word) for glyph in olib.glyphs(text))]
        print(f"  ring {example.ring} Q{example.quarter} ({' '.join(example.marks):<7}) {example.word:<10} gives {' '.join(mapped) or '-':<12} in the word: {' '.join(got) or '-'}")
        if mapped and len(mapped) == len(example.marks) and len(got) == len(mapped):
            whole.append(example.word)
    print(f"T2, every mark is in the row and everything it gives is in the word: {len(whole)} of {len(rings)}: {' '.join(whole)}")
    with_o = [example for example in rings if "o" in example.marks]
    without = [example for example in rings if "o" not in example.marks]
    for name, part in (("with the mark o", with_o), ("without it", without)):
        print(f"T2 {name}: k in {sum(1 for example in part if 'k' in olib.glyphs(example.word))} of {len(part)}, any gallows in {sum(1 for example in part if olib.GALLOWS & set(olib.glyphs(example.word)))} of {len(part)}")
    leaf = [word for word, signs in olib.T1 if "o" in signs]
    print(f"T1 with the sign o: k in {sum(1 for word in leaf if 'k' in olib.glyphs(word))} of {len(leaf)}, any gallows in {sum(1 for word in leaf if olib.GALLOWS & set(olib.glyphs(word)))} of {len(leaf)} ({' '.join(leaf)})")
    words = [example.word for example in rings]
    dealt = Counter()
    for _ in range(DEALS):
        rng.shuffle(words)
        dealt[sum(1 for example, word in zip(rings, words) if "o" in example.marks and "k" in olib.glyphs(word))] += 1
    print(f"control, the 20 words dealt anew among the groups ({DEALS} deals): words with k after a group with o -> deals {dict(sorted(dealt.items()))}")
    print()


def halves(wheel: virtual.Wheel, rng: random.Random) -> None:
    print("== K4: f in the first and second quarter, p in the third and fourth ==")
    bounds = olib.quarter_bounds(wheel)
    for name in ("prstenec2", "prstenec1", "prstenec3", "prstenec4"):
        found = [(item.text, kind, olib.quarter_of(item.middle, bounds), item.middle) for item in wheel.standing(name) for kind in gallows_of(item.text)]
        print(f"  {name}: " + "  ".join(f"{text} [{kind}] Q{quarter} {angle:.0f}°" for text, kind, quarter, angle in found))
    for text, kind, angle in CENTRE_GALLOWS:
        print(f"  centre: {text} [{kind}] at {angle:.1f}°, Q{olib.quarter_of(angle, bounds)} (the angle of the gallows itself, read off the cut of the scan)")
    real = fitting(wheel, bounds)
    centre = sum(1 for _, kind, angle in CENTRE_GALLOWS if (kind[-1] == "p" or kind == "cph") == (olib.quarter_of(angle, bounds) >= 3))
    print(f"rings 1, 3 and 4 by the transliteration: {real[0]} of {real[1]}; the centre: {centre} of {len(CENTRE_GALLOWS)}")
    dealt = Counter()
    for _ in range(DEALS):
        other = wheel
        for name in ("prstenec1", "prstenec3", "prstenec4"):
            other = olib.shuffled_ring(other, name, rng)
        dealt[fitting(other, bounds)[0]] += 1
    print(f"control, the items of rings 1, 3 and 4 dealt anew among the places of their ring ({DEALS} deals): fits -> deals {dict(sorted(dealt.items()))}")
    print("the order round ring 1 from its start: " + " ".join(kind for item in wheel.standing("prstenec1") for kind in gallows_of(item.text)))
    print()


def gallows_of(text: str) -> list[str]:
    return [glyph for glyph in olib.glyphs(text) if glyph in ("f", "p", "cfh", "cph")]


def fitting(wheel: virtual.Wheel, bounds: list[float]) -> tuple[int, int]:
    fits = total = 0
    for name in ("prstenec1", "prstenec3", "prstenec4"):
        for item in wheel.standing(name):
            for kind in gallows_of(item.text):
                total += 1
                fits += (kind in ("p", "cph")) == (olib.quarter_of(item.middle, bounds) >= 3)
    return fits, total


if __name__ == "__main__":
    main()
