"""
The end of a line written as tables "what where" and "what after what", from the text of paragraphs.

Tables  1  the class of the ending of the last word of a line against the words inside lines, per thousand
           and as a ratio, for hand 1 (it wrote the wheel), hands 2 and 3, hand 5 (it wrote f66r) and all
        2  the same for the last glyph alone
        3  the joint over the line break: last glyph of a line -> first glyph of the next line of the same
           paragraph, as "times more often than by the shares of both"
        4  the word before the last word: its last glyph against the class of the ending of the last word
        5  the commonest last words of lines, by hand
Text    as written, unreadable words dropped, lines of at least MIN_WORDS words. Nothing merged.

Run from data/: PYTHONPATH=../scripts uv run --project .. python <this file>
"""

from __future__ import annotations

import corpus
from collections import Counter

MIN_WORDS = 3
HANDS = (("1", "hand 1"), ("23", "hands 2 3"), ("5", "hand 5"), (None, "all hands"))
CLASSES = ("am", "om", "im", "m", "ly", "ry", "al", "ar", "ol", "or", "ain", "air", "dy", "edy", "ey", "y", "o", "s", "d", "l", "r", "n", "e", "other")
FLOOR = 5

Word = tuple[str, ...]


def main() -> None:
    for hands, name in HANDS:
        paragraphs = corpus.paragraphs(("unreadable",), hands=hands)
        lines = [line for paragraph in paragraphs for line in paragraph if len(line) >= MIN_WORDS]
        last = Counter(ending_class(line[-1]) for line in lines)
        inside = Counter(ending_class(word) for line in lines for word in line[1:-1])
        print(f"\n########## {name}: {len(lines)} lines of at least {MIN_WORDS} words, {sum(inside.values())} words inside")
        print("\n  1  class of the ending: last word / inside, per thousand, ratio, count of last words")
        for kind in CLASSES:
            show_row(kind, last, inside)

        last_glyph = Counter(line[-1][-1] for line in lines)
        inside_glyph = Counter(word[-1] for line in lines for word in line[1:-1])
        print("\n  2  last glyph: last word / inside, per thousand, ratio, count")
        for glyph, _ in last_glyph.most_common(12):
            show_row(glyph, last_glyph, inside_glyph)

        joints = Counter((a[-1][-1], b[0][0]) for paragraph in paragraphs for a, b in zip(paragraph, paragraph[1:]) if len(a) >= MIN_WORDS and len(b) >= MIN_WORDS)
        seams = Counter((a[-1], b[0]) for line in lines for a, b in zip(line, line[1:]))
        print("\n  3  joint over the line break: last glyph of the line -> first glyph of the next line (times more often than by shares; count), beside the same seam inside lines")
        show_lifts(joints, seams)

        before = Counter((line[-2][-1], ending_class(line[-1])) for line in lines)
        usual = Counter((a[-1], ending_class(b)) for line in lines for a, b in zip(line[:-1], line[1:-1]))
        print("\n  4  last glyph of the word before -> class of the ending of the LAST word (times more often than by shares; count), beside the same inside lines")
        show_lifts(before, usual, keep=("am", "om", "ly", "ry", "al", "ar", "ain", "dy"))

        words = Counter("".join(line[-1]) for line in lines)
        everywhere = Counter("".join(word) for line in lines for word in line)
        print("\n  5  commonest last words: word, times last, times anywhere, share last")
        print("     " + "  ".join(f"{word} {times}/{everywhere[word]} ({times / everywhere[word]:.0%})" for word, times in words.most_common(30)))


def show_row(kind: str, last: Counter, inside: Counter) -> None:
    at_end = 1000 * last[kind] / sum(last.values())
    within = 1000 * inside[kind] / sum(inside.values())
    ratio = f"{at_end / within:5.2f}" if within else "    -"
    print(f"     -{kind:6} {at_end:6.1f} / {within:6.1f}   {ratio}x   {last[kind]:5}")


def show_lifts(pairs: Counter, beside: Counter, keep: tuple[str, ...] | None = None) -> None:
    ones, others = Counter(), Counter()
    for (one, other), times in pairs.items():
        ones[one] += times
        others[other] += times
    total = sum(pairs.values())
    beside_ones, beside_others = Counter(), Counter()
    for (one, other), times in beside.items():
        beside_ones[one] += times
        beside_others[other] += times
    beside_total = sum(beside.values())
    columns = [other for other, _ in others.most_common(9)] if keep is None else list(keep)
    print("       " + " " * 14 + "".join(f"{column:>18}" for column in columns))
    for one, times in ones.most_common(9):
        cells = []
        for column in columns:
            expected = ones[one] * others[column] / total
            here = f"{pairs[one, column] / expected:4.2f}({pairs[one, column]:3})" if expected >= FLOOR else "    -     "
            usual = beside_ones[one] * beside_others[column] / beside_total if beside_total else 0
            there = f"{beside[one, column] / usual:4.2f}" if usual >= FLOOR else "   -"
            cells.append(f"{here} |{there}")
        print(f"       -{one:4} {times:5}   " + "  ".join(cells))


def ending_class(word: Word) -> str:
    last = word[-1]
    before = word[-2] if len(word) > 1 else ""
    if last == "m":
        return {"a": "am", "o": "om"}.get(before, "im" if before.startswith("i") else "m")

    if last == "y":
        if before in ("l", "r"):
            return before + "y"

        if before == "d":
            return "edy" if len(word) > 2 and word[-3] == "e" else "dy"

        return "ey" if before == "e" else "y"

    if last == "n":
        return "ain" if before.startswith("i") else "n"

    if last == "r":
        return {"a": "ar", "o": "or"}.get(before, "air" if before.startswith("i") else "r")

    if last == "l":
        return {"a": "al", "o": "ol"}.get(before, "l")

    return last if last in ("o", "s", "d", "e") else "other"


if __name__ == "__main__":
    main()
