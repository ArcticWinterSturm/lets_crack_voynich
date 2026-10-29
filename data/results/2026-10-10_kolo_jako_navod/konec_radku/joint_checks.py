"""
The start of a line and its end as one joint: does the sign a line starts with go with a closing form at its
end (M: last word ends in m or g; Y: last word ends in ly or ry)?

Looks   1  the two leaves with a column of signs before the lines, f49v (hand 1) and f66r (hand 5): the sign of
           every line and its last word; lines with the sign y, with f or p, and the rest; the chance of so
           many closing forms on the lines of one sign when the closing forms are dealt among the lines
        2  the whole book, lines that neither open nor close a paragraph: the first glyph of the line against
           M and Y at its end; and the sign the corpus takes off the first word (column letter) the same way
        3  the words of the wheel in the text of hand 1 and of all hands: times, times first and last in a line

Text    paragraphs as written, unreadable words dropped; lines of at least MIN_WORDS words in look 2.
Leaves  the pairing of signs and lines of f66r is the project's (data/f66r_sloupce.tsv); below line 66 it is
        uncertain by one line, so the count is given with those lines and without them.

Run from data/: PYTHONPATH=../scripts uv run --project .. python <this file>
"""

from __future__ import annotations

import math
import corpus
import label_pages
from collections import Counter

MIN_WORDS = 3
F49V = "f o r y e 140 k s p o 192 y e 140 164 p o 192 y e 140 d y e k y"
F66R = "y o s sh y d o f 169 x air d sh y f f y d s f c 172 x o 195 l r t o x p d"
UNSURE_F66R = range(67, 81)
WHEEL = {
    "ring 1": "saly soeos okees soefchees sos okey defo rkedam ofol sar ddal yty daiir otey dshdy dkals oty pchchy opaiin dal karody okeey daram qokar okal shkeal dydas sher saiin",
    "ring 3": "daiin otey ofchey shes okeeod lkeeol dkedar aros chedaiin eeety deeodal tchor kedar dal aiin otal daro",
    "ring 4": "aiin ar dar teodar otodal sheky oteeody",
    "centre and outside": "otodaram oparairdly olkeedal otardaly arkaldy aralarar okeely ocfhor okear dairal",
}
FIRSTS = ("y", "d", "s", "t", "p", "q", "o", "ch", "sh", "k", "l", "a", "f", "r")

Word = tuple[str, ...]


def main() -> None:
    leaves()
    book()
    wheel_words()


def leaves() -> None:
    pages = label_pages.read()
    print("1  the two leaves with a column of signs")
    pooled = []
    for name, signs, unsure in (("f49v", F49V.split(), range(0)), ("f66r", F66R.split(), UNSURE_F66R)):
        lines = [line for line in pages[name].lines if line.kind.startswith("P") and line.words]
        rows = [(int(line.locus.split(".")[1]), sign, "".join(line.words[-1]), kind_of(line.words[-1])) for sign, line in zip(signs, lines)]
        if len(signs) != len(lines):
            raise ValueError(f"{name}: {len(signs)} signs for {len(lines)} lines")

        print(f"\n   {name}: {len(rows)} lines")
        print("     " + "  ".join(f"{number}:{sign}>{last}{'*' if kind != 'o' else ''}" for number, sign, last, kind in rows))
        for label, kept in (("all lines", rows), ("without the lines whose sign is unsure", [row for row in rows if row[0] not in unsure])):
            if len(kept) == len(rows) and label != "all lines":
                continue

            report(f"{name}, {label}", kept)
        pooled += [row for row in rows if row[0] not in unsure]
    report("both leaves, lines with a sure sign", pooled)


def report(label: str, rows: list[tuple[int, str, str, str]]) -> None:
    closing = sum(kind != "o" for _, _, _, kind in rows)
    print(f"     {label}: {len(rows)} lines, {closing} end in a closing form")
    for name, signs in (("y", ("y",)), ("f or p", ("f", "p")), ("y, c, 172, 195 (last places of the row)", ("y", "c", "172", "195")), ("y, f, p", ("y", "f", "p"))):
        here = [kind != "o" for _, sign, _, kind in rows if sign in signs]
        if not here:
            continue

        chance = tail(len(rows), closing, len(here), sum(here))
        print(f"        sign {name}: {sum(here)} of {len(here)} lines; the other lines {closing - sum(here)} of {len(rows) - len(here)}; so many or more when dealt anew: {chance:.2%}")


def tail(lines: int, closing: int, drawn: int, seen: int) -> float:
    """
    The chance that at least seen of the drawn lines are closing ones when closing of all lines are.
    """
    total = math.comb(lines, drawn)
    return sum(math.comb(closing, k) * math.comb(lines - closing, drawn - k) for k in range(seen, min(closing, drawn) + 1)) / total


def book() -> None:
    print("\n2  the whole book: lines of at least three words that neither open nor close a paragraph")
    for hands, name in (("1", "hand 1"), ("23", "hands 2 3"), (None, "all hands")):
        found = corpus.paragraph_tokens(hands=hands)
        rows = []
        for paragraph in found:
            for line in paragraph[1:-1]:
                words = [word for token in line for word in corpus.words_of(token, ("unreadable",))]
                if len(words) < MIN_WORDS:
                    continue

                rows.append((words[0][0], line[0].letter, kind_of(words[-1])))
        base_m = sum(kind == "M" for _, _, kind in rows) / len(rows)
        base_y = sum(kind == "Y" for _, _, kind in rows) / len(rows)
        print(f"\n   {name}: {len(rows)} lines; M {base_m:.1%}, Y {base_y:.1%}")
        print("     first glyph of the line: lines, share M (distance from the share of all lines in its deviations), share Y")
        firsts = Counter(first for first, _, _ in rows)
        for first in FIRSTS:
            show(first, [kind for glyph, _, kind in rows if glyph == first], base_m, base_y)
        print("     sign the corpus takes off the first word (letter): lines, share M, share Y")
        for letter, _ in Counter(letter for _, letter, _ in rows).most_common(7):
            show(letter, [kind for _, sign, kind in rows if sign == letter], base_m, base_y)
        del firsts


def show(label: str, kinds: list[str], base_m: float, base_y: float) -> None:
    if len(kinds) < 20:
        return

    share_m = kinds.count("M") / len(kinds)
    share_y = kinds.count("Y") / len(kinds)
    deviation_m = (share_m - base_m) / math.sqrt(base_m * (1 - base_m) / len(kinds))
    deviation_y = (share_y - base_y) / math.sqrt(base_y * (1 - base_y) / len(kinds))
    print(f"       {label:4} {len(kinds):5}   M {share_m:6.1%} ({deviation_m:+.1f})   Y {share_y:6.1%} ({deviation_y:+.1f})")


def wheel_words() -> None:
    print("\n3  the words of the wheel in the text: times, first in its line, last in its line (lines of at least three words)")
    for hands, name in (("1", "hand 1"), (None, "all hands")):
        lines = [line for paragraph in corpus.paragraphs(("unreadable",), hands=hands) for line in paragraph if len(line) >= MIN_WORDS]
        times, first, last = Counter(), Counter(), Counter()
        for line in lines:
            for place, word in enumerate(line):
                text = "".join(word)
                times[text] += 1
                first[text] += place == 0
                last[text] += place == len(line) - 1
        words = sum(len(line) for line in lines)
        print(f"\n   {name}: {len(lines)} lines, {words} words; a word is last in {len(lines) / words:.1%} of cases")
        for ring, written in WHEEL.items():
            shown = "  ".join(f"{word} {times[word]}/{first[word]}/{last[word]}" for word in written.split())
            print(f"     {ring}: {shown}")


def kind_of(word: Word) -> str:
    if word[-1] in ("m", "g"):
        return "M"

    if word[-1] == "y" and len(word) > 1 and word[-2] in ("l", "r"):
        return "Y"

    return "o"


if __name__ == "__main__":
    main()
