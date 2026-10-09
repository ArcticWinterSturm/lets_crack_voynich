"""
Opponent of direction "citelnost": the candidates K1 to K6 done again by code of my own on the set of examples,
and the quick controls the task asks for.

1. The unwrappings written again here (not imported from cit): the end as ring 4 carries it, the frame, the tall
   sign and the end, the end with the count of e, the skeleton. "Fits k of n" on T1 (signs beside a word of the
   column of f66r), T2 (marks before a word on rings 3 and 1) and T3 (three words of the wheel against three of
   the leaf).
2. The same with the groups of marks dealt again among the words of T2 and the groups of signs among the words
   of T1 (SHUFFLES times): the real count, the usual one, how often a shuffle does as well.
3. K4 on T3 with the items of ring 4 dealt again among their places.
4. The skeleton on the other places where the wheel and the leaf, or two quarters of the wheel, are said to
   write the same thing (trial 13 of the page, and ring 1 above 171).
5. The lines the notes of the seeker show as examples, unwrapped again, and the numbers of the sample the eye
   looked at (most written end, the longest run and where it stands).

Nothing is merged unless a line says so. No test against chance beyond the shuffles of points 2 and 3.

Run from data/: PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python <this folder>/op_set.py
"""

from __future__ import annotations

import re
import csv
import random
import f57v_reading as reading
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual
from pathlib import Path
from collections import Counter

GLYPHS = re.compile(r"c[ktpf]h|ch|sh|i+|.")
TOKENS = Path("corpus/tokens.tsv")
TALL = {"k": "k", "t": "t", "p": "p", "f": "f", "ckh": "k", "cth": "t", "cph": "p", "cfh": "f"}
ROW = "prstenec2"
INNER = "prstenec4"
PLACE = 360 / 68
ROW_SIGNS = ("o", "l", "d", "r", "v", "x", "k", "m", "f", "169", "t", "r?", "170", "171", "y", "c", "172")
SHUFFLES = 200
SEED = 9102026

T1 = (
    ("rary", ("y", "o")),
    ("sals", ("s", "sh")),
    ("qor", ("y", "d", "o")),
    ("dary", ("f", "169")),
    ("ykeol", ("x", "air", "d")),
    ("saly", ("sh", "y")),
    ("salf", ("f", "f")),
    ("fary", ("y", "o")),
    ("qotesy", ("d", "s", "f")),
    ("ykaly", ("c", "172")),
    ("doly", ("x", "t")),
    ("saiin", ("o", "172", "l")),
    ("qokal", ("r", "t")),
    ("qolsa", ("o", "x", "p")),
    ("raral", ("d",)),
)
T2 = (
    (("o", "d"), "okeeod"),
    (("l", "o"), "lkeeol"),
    (("y", "f"), "aros"),
    (("s", "y"), "chedaiin"),
    (("k",), "eeety"),
    (("x",), "deeodal"),
    (("v", "o"), "tchor"),
    (("sh",), "kedar"),
    (("172",), "daiin"),
    (("v",), "saly"),
    (("v", "s", "ar"), "okees"),
    (("o", "d"), "soefchees"),
    (("l", "g"), "sos"),
    (("f", "o"), "rkedam"),
    (("sh",), "ofol"),
    (("s", "y"), "daiir"),
    (("a", "r"), "opaiin"),
    (("v", "r"), "okeey"),
    (("d", "o", "l"), "shkeal"),
    (("o", "k"), "sher"),
)
T3 = (("daiin", "daiin"), ("otey", "oteedy"), ("ofchey", "opchedy"))
OTHER_SAME = {
    "leaf line 25 against the start of ring 3 (trial 13)": (("daiin", "daiin"), ("otey", "otchedy"), ("ofchey", "tolchedy")),
    "leaf line 9 against ring 1, end of quarter 2 (trial 13)": (("daiir", "dar"), ("otey", "okeey"), ("dshdy", "shdy")),
    "ring 1 above 171, quarter against quarter (trial 11)": (("okey", "otey"), ("okey", "okeey"), ("otey", "okeey")),
    "ring 3 start read ofeeey as the transcription's second reading": (("daiin", "daiin"), ("otey", "oteedy"), ("ofeeey", "opchedy")),
}
SHOWN = (("f66r", 51), ("f66r", 54), ("f78r", 4), ("f78r", 5), ("f78r", 7), ("f78r", 8), ("f78r", 9))


def main() -> None:
    rng = random.Random(SEED)
    unwrappings = {
        "K1 skeleton": skeleton,
        "K1 skeleton, k=t sh=ch": skeleton_merged,
        "K2 end": lambda glyphs: [end_of(glyphs)[0]],
        "K2 end, dy as y": lambda glyphs: [dy_as_y(end_of(glyphs)[0])],
        "K3 frame": frame,
        "K3 frame, dy as y": lambda glyphs: [dy_as_y(unit) for unit in frame(glyphs)],
        "K5 end and count of e": lambda glyphs: [f"{end_of(glyphs)[0]}{count_of_e(glyphs)}"],
        "K5 the same, dy as y": lambda glyphs: [f"{dy_as_y(end_of(glyphs)[0])}{count_of_e(glyphs)}"],
        "K6 tall sign and end": tall_and_end,
        "K6 the same, dy as y, p as f": lambda glyphs: [{"dy": "y", "p": "f"}.get(unit, unit) for unit in tall_and_end(glyphs)],
    }

    print("## 1 and 2. fits on the set; marks and signs dealt again among the words")
    print(f"  {'unwrapping':<30} T3     T2 all (shuffled usual, as good or better)   T1 all (shuffled usual, as good or better)")
    for name, unwrap in unwrappings.items():
        same = sum(unwrap(glyphs_of(wheel)) == unwrap(glyphs_of(leaf)) for wheel, leaf in T3)
        marks = fits([word for _, word in T2], [signs for signs, _ in T2], unwrap)
        beside = fits([word for word, _ in T1], [signs for _, signs in T1], unwrap)
        dealt_marks = dealt_again([word for _, word in T2], [signs for signs, _ in T2], unwrap, rng)
        dealt_beside = dealt_again([word for word, _ in T1], [signs for _, signs in T1], unwrap, rng)
        print(
            f"  {name:<30} {same} of 3  {marks:>2} of 20 ({usual(dealt_marks)}, {sum(found >= marks for found in dealt_marks)} of {SHUFFLES})"
            f"{'':<16} {beside:>2} of 15 ({usual(dealt_beside)}, {sum(found >= beside for found in dealt_beside)} of {SHUFFLES})"
        )

    print("\n  which items fit")
    for name in ("K1 skeleton", "K2 end", "K3 frame"):
        unwrap = unwrappings[name]
        marked = [f"({' '.join(signs)}) {word}" for signs, word in T2 if all(sign in bare(unwrap(glyphs_of(word))) for sign in signs)]
        beside = [f"{word}: {' '.join(signs)}" for word, signs in T1 if all(sign in bare(unwrap(glyphs_of(word))) for sign in signs)]
        print(f"  {name:<14} T2: {'; '.join(marked) or 'none'}   T1: {'; '.join(beside) or 'none'}")

    print("\n## 3. K4 (frame through the disk four places on, quarter from the count of e) on T3")
    real = disk(ring_texts(), 4)
    print(f"  real ring 4: {k4_same(real)} of 3    " + "   ".join(f"{wheel} {shown(k4(real, wheel))} | {leaf} {shown(k4(real, leaf))}" for wheel, leaf in T3))
    texts = ring_texts()
    found = []
    for _ in range(SHUFFLES):
        dealt = texts[:]
        rng.shuffle(dealt)
        found.append(k4_same(disk(dealt, 4)))
    print(f"  ring 4 with its items dealt again among their places, {SHUFFLES} times: {dict(sorted(Counter(found).items()))} (of 3 -> how many shuffles)")
    print(f"  every copy in the quarter instead of the first: otey {k4_all(real, 'otey')}, oteedy {k4_all(real, 'oteedy')}, ofchey {k4_all(real, 'ofchey')}, opchedy {k4_all(real, 'opchedy')}")

    print("\n## 4. the skeleton on other places said to write the same thing")
    for title, pairs in OTHER_SAME.items():
        for name in ("K1 skeleton", "K1 skeleton, k=t sh=ch"):
            unwrap = unwrappings[name]
            same = sum(unwrap(glyphs_of(one)) == unwrap(glyphs_of(other)) for one, other in pairs)
            said = "   ".join(f"{one} {shown(unwrap(glyphs_of(one)))} | {other} {shown(unwrap(glyphs_of(other)))}" for one, other in pairs)
            print(f"  {title}\n    {name:<24} {same} of {len(pairs)}   {said}")

    lines = read_lines()
    print("\n## 5. the lines the notes show, unwrapped again")
    for page, locus in SHOWN:
        words = lines[(page, locus)]
        print(f"  {page}.{locus}  {' '.join(words)}")
        for name in ("K2 end", "K3 frame", "K6 tall sign and end", "K5 end and count of e", "K1 skeleton"):
            print(f"      {name:<24} {'  '.join(shown(unwrappings[name](glyphs_of(word))) for word in words)}")

    sample = sample_lines(lines)
    words = [word for _, line in sample for word in line]
    print(f"\n  the sample: {len(sample)} lines, {len(words)} words")
    for name in ("K2 end", "K2 end, dy as y", "K5 end and count of e", "K6 tall sign and end"):
        unwrap = unwrappings[name]
        stream = [(place, unit) for place, line in sample for word in line for unit in unwrap(glyphs_of(word))]
        units = [unit for _, unit in stream]
        most, written = Counter(units).most_common(1)[0]
        length, where = longest_run(stream)
        print(f"  {name:<24} {len(units)} units, {len(set(units))} different, most written {most} {written}; longest run {length}, at {where}")

    tall = Counter(next((TALL[glyph] for glyph in glyphs_of(word) if glyph in TALL), "none") for word in words)
    print(f"  tall sign of the words of the sample: {dict(tall.most_common())}")
    print(f"  count of e of the words of the sample: {dict(sorted(Counter(count_of_e(glyphs_of(word)) for word in words).items()))}")


def glyphs_of(word: str) -> tuple[str, ...]:
    return tuple(GLYPHS.findall(word))


def end_of(glyphs: tuple[str, ...]) -> tuple[str, tuple[str, ...]]:
    """
    The end of a word as ring 4 carries it whole (aiin, dar, ar; dy apart as the task lists it), else the last
    sign; and what stands before it.
    """
    if len(glyphs) >= 3 and glyphs[-3] == "a" and set(glyphs[-2]) == {"i"} and glyphs[-1] == "n":
        return "aiin", glyphs[:-3]

    for piece in (("d", "a", "r"), ("a", "r"), ("d", "y")):
        if glyphs[-len(piece) :] == piece:
            return "".join(piece), glyphs[: -len(piece)]

    return glyphs[-1], glyphs[:-1]


def dy_as_y(unit: str) -> str:
    return "y" if unit == "dy" else unit


def frame(glyphs: tuple[str, ...]) -> list[str]:
    end, before = end_of(glyphs)
    return [before[0], end] if before else [end]


def tall_and_end(glyphs: tuple[str, ...]) -> list[str]:
    end, before = end_of(glyphs)
    tall = next((TALL[glyph] for glyph in before if glyph in TALL), None)
    return [tall, end] if tall else [end]


def count_of_e(glyphs: tuple[str, ...]) -> int:
    return min(3, sum(glyph == "e" for glyph in glyphs))


def skeleton(glyphs: tuple[str, ...]) -> list[str]:
    """
    K1 as its steps say: every e struck out, d between e and the last y struck out, p read as f.
    """
    kept = list(glyphs)
    if len(kept) >= 3 and kept[-3:] == ["e", "d", "y"]:
        del kept[-2]

    return ["f" if glyph == "p" else "cfh" if glyph == "cph" else glyph for glyph in kept if glyph != "e"]


def skeleton_merged(glyphs: tuple[str, ...]) -> list[str]:
    merged = {"t": "k", "cth": "ckh", "sh": "ch"}
    return ["i" if set(glyph) == {"i"} else merged.get(glyph, glyph) for glyph in skeleton(glyphs)]


def bare(units: list[str]) -> list[str]:
    """
    Units as bare signs to hold against the signs beside a word: the number of the quarter taken off.
    """
    return [unit if unit.isdigit() else unit.rstrip("0123") for unit in units]


def fits(words: list[str], groups: list[tuple[str, ...]], unwrap) -> int:
    return sum(all(sign in bare(unwrap(glyphs_of(word))) for sign in signs) for word, signs in zip(words, groups))


def dealt_again(words: list[str], groups: list[tuple[str, ...]], unwrap, rng: random.Random) -> list[int]:
    found = []
    for _ in range(SHUFFLES):
        dealt = groups[:]
        rng.shuffle(dealt)
        found.append(fits(words, dealt, unwrap))
    return found


def usual(found: list[int]) -> str:
    counts = Counter(found)
    return "usually " + " or ".join(str(value) for value, _ in counts.most_common(2))


def shown(units: list[str]) -> str:
    return "·".join(units) if units else "∅"


def ring_texts() -> list[str]:
    return [item.text for item in new_wheel().standing(INNER)]


def new_wheel() -> virtual.Wheel:
    return virtual.Wheel(reading.joined(turntable.ring_items()))


def disk(texts: list[str], places: float) -> dict[str, list[tuple[int, str]]]:
    """
    Ring 4 turned clockwise by a number of places, its places carrying the given texts in order: text ->
    (quarter of the row above, sign of the row above) for every copy, in the order of the ring. An item whose
    middle is further than half a place from every sign of the row, and under none, is left out, as in cit2.
    """
    wheel = new_wheel()
    wheel.turn(INNER, places * PLACE)
    row = wheel.standing(ROW)
    table: dict[str, list[tuple[int, str]]] = {}
    for text, item in zip(texts, wheel.standing(INNER)):
        place = min(range(len(row)), key=lambda at: virtual.apart(row[at].middle, item.middle))
        if not row[place].covers(item.middle) and virtual.apart(row[place].middle, item.middle) > PLACE / 2:
            continue

        table.setdefault(text, []).append((place // 17 + 1, ROW_SIGNS[place % 17]))
    return table


def disk_sign(sign: str) -> str:
    sign = TALL.get(sign, sign)
    return {"dy": "y", "p": "f"}.get(sign, sign)


def k4(table: dict[str, list[tuple[int, str]]], word: str) -> list[str]:
    glyphs = glyphs_of(word)
    quarter = count_of_e(glyphs) + 1
    out = []
    for sign in frame(glyphs):
        copies = table.get(disk_sign(sign))
        if copies is None:
            continue

        here = [row for stands, row in copies if stands == quarter]
        out.append(here[0] if here else "∅")
    return out


def k4_all(table: dict[str, list[tuple[int, str]]], word: str) -> str:
    glyphs = glyphs_of(word)
    quarter = count_of_e(glyphs) + 1
    parts = []
    for sign in frame(glyphs):
        here = [row for stands, row in table.get(disk_sign(sign), []) if stands == quarter]
        parts.append("/".join(here) or "∅")
    return f"(quarter {quarter}) " + " · ".join(parts)


def k4_same(table: dict[str, list[tuple[int, str]]]) -> int:
    return sum(k4(table, wheel) == k4(table, leaf) for wheel, leaf in T3)


def read_lines() -> dict[tuple[str, int], list[str]]:
    """
    The paragraph lines of the book by page and locus, a line a list of words without the extra sign before
    its first word; words with a doubtful or rare sign left out.
    """
    lines: dict[tuple[str, int], list[str]] = {}
    with TOKENS.open(encoding="utf-8", newline="") as source:
        for token in csv.DictReader(source, delimiter="\t", quoting=csv.QUOTE_NONE):
            if token["kind"] != "P" or token["noise"] != "-" or not token["written"].isalpha():
                continue

            word = token["stem"] if token["stem"].isalpha() else token["written"]
            lines.setdefault((token["page"], int(token["locus"])), []).append(word)
    return lines


def sample_lines(lines: dict[tuple[str, int], list[str]]) -> list[tuple[str, list[str]]]:
    """
    The sample of the notes: the first ten lines of f66r and the first two paragraphs of f78r and of f103r.
    """
    opens: dict[tuple[str, int], bool] = {}
    with TOKENS.open(encoding="utf-8", newline="") as source:
        for token in csv.DictReader(source, delimiter="\t", quoting=csv.QUOTE_NONE):
            if token["kind"] == "P":
                opens.setdefault((token["page"], int(token["locus"])), token["opens"] == "1")

    sample = [(f"f66r.{locus}", words) for (page, locus), words in lines.items() if page == "f66r"][:10]
    for page in ("f78r", "f103r"):
        paragraphs = 0
        for (other, locus), words in lines.items():
            if other != page:
                continue

            paragraphs += opens[(other, locus)] or paragraphs == 0
            if paragraphs > 2:
                break

            sample.append((f"{page}.{locus}", words))
    return sample


def longest_run(stream: list[tuple[str, str]]) -> tuple[int, str]:
    best, where = 1, stream[0][0]
    run, start = 1, 0
    for place in range(1, len(stream)):
        if stream[place][1] == stream[place - 1][1]:
            run += 1
        else:
            run, start = 1, place

        if run > best:
            best, where = run, f"{stream[start][0]} to {stream[place][0]} ({stream[place][1]})"
    return best, where


if __name__ == "__main__":
    main()
