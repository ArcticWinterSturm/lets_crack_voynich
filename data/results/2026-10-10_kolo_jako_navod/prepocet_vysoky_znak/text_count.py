"""
Second count, key vysoky_znak: the tables of the report counted again from the text of the book, by my own
definitions (the first agent's scripts not opened).

Text: the text of paragraphs (loci P) of hands 1, 2, 3 from the corpus table (corpus.paragraph_tokens). A first
line is the first line of a paragraph as the corpus cuts paragraphs. Written form: the word as the
transliteration has it; a word with an unreadable glyph (?) is not counted and breaks the neighbourhood.
Bucket form: layers noise, letters, bucket. Nothing is merged: k and t, f and p, ch and sh stay apart.

A tall sign: k t p f, and set in a bench ckh cth cph cfh. Two-legged plain: k, t. What stands right before a
sign: the glyph before it in its word; for the first glyph of a word the last glyph of the word before it in
the line (nothing for the first word of a line).

Tables:
  1  end of the word before -> the next word: has a tall sign, has plain k, has plain t, has ckh or cth,
     starts with a tall sign; share of t among plain k and t (signs of the next word)
  2  what stands right before the two-legged plain sign -> t out of k + t
  3  the open sign (not after l r d s sh inside the word, not after the start qo, not first after a word on -l):
     the next open sign of the line the same; across the line break; dealt anew within the page; and deals that
     keep more fixed
  5  the tall sign and the bench, hand 1

Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python <this file>
"""

from __future__ import annotations

import random
import corpus
from lines import GLYPHS
from collections import Counter
from collections import defaultdict

HANDS = ("1", "2", "3")
TALL = ("k", "t", "p", "f", "ckh", "cth", "cph", "cfh")
BENCHED = ("ckh", "cth", "cph", "cfh")
ENDS = ("y", "n", "o", "s", "r", "l", "d")
DEALS = 200
BUCKET = ("noise", "letters", "bucket")
Word = tuple[str, ...]


def main() -> None:
    written = {hand: written_paragraphs(hand) for hand in HANDS}
    bucket = {hand: corpus.paragraphs(BUCKET, hands=hand) for hand in HANDS}
    for hand in HANDS:
        lines = [line for paragraph in written[hand] for line in paragraph]
        print(f"hand {hand}: paragraphs {len(written[hand])}, lines {len(lines)}, of them not first {sum(len(p) - 1 for p in written[hand])}, words {sum(len(line) for line in lines)}")

    print("\n# TABLE 1, bucket form, lines not first of a paragraph")
    table_one({"1": later(bucket["1"]), "2+3": later(bucket["2"]) + later(bucket["3"])}, floor=2)
    print("\n# TABLE 1, the same with words of one glyph kept")
    table_one({"1": later(bucket["1"]), "2+3": later(bucket["2"]) + later(bucket["3"])}, floor=1)
    print("\n# TABLE 1, written form, lines not first of a paragraph (words of one glyph kept)")
    table_one({"1": later(written["1"]), "2+3": later(written["2"]) + later(written["3"])}, floor=1)
    print("\n# TABLE 1, bucket form, all lines")
    table_one({"1": flat(bucket["1"]), "2+3": flat(bucket["2"]) + flat(bucket["3"])}, floor=1)

    print("\n# TABLE 2, written form, lines not first of a paragraph, the first word of the line left out")
    table_two({hand: later(written[hand]) for hand in HANDS}, skip_first=True)
    print("\n# TABLE 2, the same with the first word of the line counted")
    table_two({hand: later(written[hand]) for hand in HANDS}, skip_first=False)
    print("\n# TABLE 2, all lines, first word left out")
    table_two({hand: flat(written[hand]) for hand in HANDS}, skip_first=True)

    print("\n# TABLE 5, the tall sign and the bench")
    for hand in HANDS:
        table_five(flat(written[hand]), f"hand {hand}, all lines, written form")
    table_five(later(written["1"]), "hand 1, lines not first, written form")

    print("\n# TABLE 3, the state of the open choice")
    rng = random.Random(57)
    for hand in HANDS:
        table_three(hand, rng)


def written_paragraphs(hand: str) -> list[list[list[Word | None]]]:
    """
    Paragraphs of lines of words as written; a word with an unreadable glyph is None.
    """
    out = []
    for paragraph in corpus.paragraph_tokens(hands=hand):
        lines = [[None if "?" in token.written else tuple(GLYPHS.findall(token.written)) for token in line] for line in paragraph]
        out.append(lines)
    return out


def later(paragraphs: list) -> list:
    return [line for paragraph in paragraphs for line in paragraph[1:]]


def flat(paragraphs: list) -> list:
    return [line for paragraph in paragraphs for line in paragraph]


def table_one(texts: dict[str, list], floor: int) -> None:
    for name, lines in texts.items():
        rows: dict[str, Counter] = defaultdict(Counter)
        for line in lines:
            for first, second in zip(line, line[1:]):
                if first is None or second is None or len(first) < floor or len(second) < floor:
                    continue

                seen = Counter(second)
                for end in (first[-1], "any"):
                    row = rows[end]
                    row["pairs"] += 1
                    row["tall"] += any(sign in TALL for sign in second)
                    row["k"] += "k" in second
                    row["t"] += "t" in second
                    row["bench"] += "ckh" in second or "cth" in second
                    row["first"] += second[0] in TALL
                    row["first plain"] += second[0] in ("k", "t", "p", "f")
                    row["k signs"] += seen["k"]
                    row["t signs"] += seen["t"]
                    row["k words"] += "k" in second and "t" not in second
                    row["t words"] += "t" in second and "k" not in second
        whole = rows["any"]
        print(f"  {name}: pairs {whole['pairs']}")
        print(f"    {'end':<4}{'pairs':>7}{'tall %':>8}{'k x':>7}{'t x':>7}{'bench x':>9}{'first x':>9}{'first plain x':>15}{'t of k+t signs':>16}{'t of k+t words':>16}")
        for end in ENDS + ("any",):
            row = rows[end]
            if not row["pairs"]:
                continue

            def times(key: str) -> float:
                return (row[key] / row["pairs"]) / (whole[key] / whole["pairs"]) if whole[key] else float("nan")

            signs = row["t signs"] / max(1, row["k signs"] + row["t signs"])
            words = row["t words"] / max(1, row["k words"] + row["t words"])
            print(f"    -{end:<3}{row['pairs']:>7}{100 * row['tall'] / row['pairs']:>8.1f}{times('k'):>7.2f}{times('t'):>7.2f}{times('bench'):>9.2f}{times('first'):>9.2f}{times('first plain'):>15.2f}{signs:>16.2f}{words:>16.2f}")


def places(line: list, skip_first: bool = False) -> list[dict]:
    """
    Every two-legged plain sign of a line with what stands before it.
    """
    found = []
    for number, word in enumerate(line):
        if word is None or (skip_first and number == 0):
            continue

        previous = line[number - 1] if number else None
        for index, sign in enumerate(word):
            if sign not in ("k", "t"):
                continue

            inside = word[index - 1] if index else None
            across = previous[-1] if not index and previous else None
            found.append({"sign": sign, "word": word, "number": number, "index": index, "inside": inside, "across": across, "two": word[index - 2] if index > 1 else None, "start_qo": word[:2] == ("q", "o") and index == 2, "start_o": word[0] == "o" and index == 1, "first_word": number == 0, "no_word_before": not index and number > 0 and previous is None})
    return found


def table_two(texts: dict[str, list], skip_first: bool) -> None:
    kinds = {
        "after l inside the word": lambda p: p["inside"] == "l",
        "after ol inside the word": lambda p: p["inside"] == "l" and p["two"] == "o",
        "after the start qo": lambda p: p["start_qo"],
        "after che or she": lambda p: p["inside"] == "e" and p["two"] in ("ch", "sh"),
        "after ch or sh at once": lambda p: p["inside"] in ("ch", "sh"),
        "after e (any)": lambda p: p["inside"] == "e",
        "first sign after a word on -l": lambda p: p["across"] == "l",
        "first sign after a word on -y": lambda p: p["across"] == "y",
        "first sign after a word on -r": lambda p: p["across"] == "r",
        "first sign after a word on -n": lambda p: p["across"] == "n",
        "first sign after a word on -o": lambda p: p["across"] == "o",
        "first sign after a word on -s": lambda p: p["across"] == "s",
        "first sign after a word on -d": lambda p: p["across"] == "d",
        "first sign of the first word of the line": lambda p: p["first_word"] and p["index"] == 0,
        "after the start o": lambda p: p["start_o"],
        "after o inside (any o)": lambda p: p["inside"] == "o",
        "after y inside the word": lambda p: p["inside"] == "y",
        "after a lone c": lambda p: p["inside"] == "c",
        "after r inside the word": lambda p: p["inside"] == "r",
        "after d inside the word": lambda p: p["inside"] == "d",
        "after s inside the word": lambda p: p["inside"] == "s",
        "after a inside the word": lambda p: p["inside"] == "a",
        "overall": lambda p: True,
    }
    counts = {hand: {kind: [0, 0] for kind in kinds} for hand in texts}
    benched = {hand: Counter() for hand in texts}
    for hand, lines in texts.items():
        for line in lines:
            for place in places(line, skip_first):
                for kind, test in kinds.items():
                    if test(place):
                        counts[hand][kind][1] += 1
                        counts[hand][kind][0] += place["sign"] == "t"
            for number, word in enumerate(line):
                if word is None or (skip_first and number == 0):
                    continue
                benched[hand].update(sign for sign in word if sign in BENCHED)

    print(f"    {'what stands before':<42}" + "".join(f"{'hand ' + hand:>22}" for hand in texts) + f"{'hands 2+3':>22}")
    for kind in kinds:
        cells = [counts[hand][kind] for hand in texts]
        both = [counts["2"][kind][0] + counts["3"][kind][0], counts["2"][kind][1] + counts["3"][kind][1]]
        print(f"    {kind:<42}" + "".join(f"{said(t, n):>22}" for t, n in cells + [both]))
    cells = [(benched[hand]["cth"], benched[hand]["cth"] + benched[hand]["ckh"]) for hand in texts]
    print(f"    {'set in a bench, cth of cth + ckh':<42}" + "".join(f"{said(t, n):>22}" for t, n in cells))
    cells = [(benched[hand]["cph"], benched[hand]["cph"] + benched[hand]["cfh"]) for hand in texts]
    print(f"    {'set in a bench, cph of cph + cfh':<42}" + "".join(f"{said(t, n):>22}" for t, n in cells))


def said(part: int, whole: int) -> str:
    return f"{part} of {whole} ({100 * part / whole:.0f} %)" if whole else "0 of 0"


def table_five(lines: list, name: str) -> None:
    seen = Counter()
    words = 0
    for line in lines:
        for word in line:
            if word is None:
                continue

            words += 1
            seen["words with a compound"] += any(sign in BENCHED for sign in word)
            for index, sign in enumerate(word):
                if sign in BENCHED:
                    seen["set in the bench"] += 1
                if sign in ("k", "t", "p", "f") and index + 1 < len(word) and word[index + 1] in ("ch", "sh"):
                    seen["tall sign then bench"] += 1
                if sign in ("ch", "sh") and index + 1 < len(word) and word[index + 1] in ("k", "t", "p", "f"):
                    seen["bench then tall sign"] += 1
    meet = seen["set in the bench"] + seen["tall sign then bench"] + seen["bench then tall sign"]
    print(f"  {name}: words {words}; set in the bench {seen['set in the bench']}, tall sign then bench {seen['tall sign then bench']}, bench then tall sign {seen['bench then tall sign']}; all three {meet}; compound of them {100 * seen['set in the bench'] / meet:.1f} %; words with a compound {seen['words with a compound']} ({100 * seen['words with a compound'] / words:.1f} %)")


def is_open(place: dict) -> bool:
    if place["inside"] in ("l", "r", "d", "s", "sh"):
        return False
    if place["start_qo"]:
        return False
    return place["across"] != "l"


def table_three(hand: str, rng: random.Random) -> None:
    pages: dict[str, list[list[list[dict]]]] = defaultdict(list)
    for paragraph in corpus.paragraph_tokens(hands=hand):
        kept = []
        for number, line in enumerate(paragraph):
            words = [None if "?" in token.written else tuple(GLYPHS.findall(token.written)) for token in line]
            kept.append({"first_line": number == 0, "places": [place for place in places(words) if is_open(place)], "all": places(words), "words": words})
        pages[paragraph[0][0].page].append(kept)

    for name, wanted in (("lines not first of a paragraph", False), ("all lines", True)):
        inside, across = [], []
        for page, paragraphs in pages.items():
            for paragraph in paragraphs:
                lines = [line for line in paragraph if wanted or not line["first_line"]]
                for line in lines:
                    signs = [place["sign"] for place in line["places"]]
                    inside += [(page, one, other) for one, other in zip(signs, signs[1:])]
                for one, other in zip(lines, lines[1:]):
                    if one["places"] and other["places"]:
                        across.append((page, one["places"][-1]["sign"], other["places"][0]["sign"]))
        same = sum(one == other for _, one, other in inside) / len(inside)
        over = sum(one == other for _, one, other in across) / len(across)
        share = sum(sign == "t" for _, one, other in inside for sign in (one,)) / len(inside)
        print(f"  hand {hand}, {name}: pairs inside lines {len(inside)}, same {100 * same:.1f} %; across the break {len(across)}, same {100 * over:.1f} %; share of t among first signs {100 * share:.1f} %")

    for name, key in (
        ("open signs of the page dealt anew", lambda place: 0),
        ("dealt only among places with the same thing before (inside glyph, or the end of the word before)", lambda place: (place["inside"], place["across"])),
        ("dealt only among places in the same word (the word as written with k and t as one)", lambda place: tuple("K" if sign in ("k", "t") else sign for sign in place["word"])),
    ):
        real, dealt_inside, dealt_across = deal(pages, key, rng)
        mean_inside = sum(dealt_inside) / len(dealt_inside)
        mean_across = sum(dealt_across) / len(dealt_across)
        print(f"    {name}: inside {100 * real[0]:.1f} % against {100 * mean_inside:.1f} % (deals at or above {sum(d >= real[0] for d in dealt_inside)} of {DEALS}); across {100 * real[1]:.1f} % against {100 * mean_across:.1f} % (at or above {sum(d >= real[1] for d in dealt_across)} of {DEALS})")

    without, kept = 0, 0
    for paragraphs in pages.values():
        for paragraph in paragraphs:
            for line in paragraph:
                if line["first_line"]:
                    continue
                for one, other in zip(line["places"], line["places"][1:]):
                    if one["word"] == other["word"] or switched(one["word"]) == other["word"]:
                        continue
                    kept += 1
                    without += one["sign"] == other["sign"]
    print(f"    pairs whose two words are not the same word (nor the same with k and t changed): {without} of {kept} the same ({100 * without / kept:.1f} %)")


def switched(word: Word) -> Word:
    return tuple({"k": "t", "t": "k"}.get(sign, sign) for sign in word)


def deal(pages: dict, key, rng: random.Random) -> tuple[tuple[float, float], list[float], list[float]]:
    """
    The share of same pairs inside lines and across breaks (lines not first), and the same after the signs k and t
    are dealt anew among the open places of a page that share key(place).
    """
    def shares(signs_of) -> tuple[float, float]:
        same, pairs, over, breaks = 0, 0, 0, 0
        for paragraphs in pages.values():
            for paragraph in paragraphs:
                lines = [line for line in paragraph if not line["first_line"]]
                for line in lines:
                    signs = [signs_of(place) for place in line["places"]]
                    pairs += len(signs) - 1 if signs else 0
                    same += sum(one == other for one, other in zip(signs, signs[1:]))
                for one, other in zip(lines, lines[1:]):
                    if one["places"] and other["places"]:
                        breaks += 1
                        over += signs_of(one["places"][-1]) == signs_of(other["places"][0])
        return same / pairs, over / breaks

    real = shares(lambda place: place["sign"])
    inside, across = [], []
    for _ in range(DEALS):
        given: dict[int, str] = {}
        for paragraphs in pages.values():
            groups: dict = defaultdict(list)
            for paragraph in paragraphs:
                for line in paragraph:
                    if line["first_line"]:
                        continue
                    for place in line["places"]:
                        groups[key(place)].append(place)
            for group in groups.values():
                signs = [place["sign"] for place in group]
                rng.shuffle(signs)
                for place, sign in zip(group, signs):
                    given[id(place)] = sign
        one, other = shares(lambda place: given[id(place)])
        inside.append(one)
        across.append(other)
    return real, inside, across


if __name__ == "__main__":
    main()
