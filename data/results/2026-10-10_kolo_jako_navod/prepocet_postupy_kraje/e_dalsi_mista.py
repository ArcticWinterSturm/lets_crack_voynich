"""
More places for the ledger of procedures 1 and 2 of the report "postupy".

Circles   Step 3 of procedure 1 (before a gallows o, after -o nothing; before a d, after -r and -s nothing;
          before a bench nothing) on the words of the texts written in circles (kind C) and on rays (R),
          without step 4 (the report: q is added in lines only) and with it; f57v left out.
Wheel     The same step on the words of ring 4 and of the centre of the wheel.
Leaves    The closed ends dealt anew inside one leaf: how often all of them fall on the lines with a sign of
          the end or the middle of the row. Kept fixed: the number of closed lines of the leaf and the signs.

Run from data/: PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python <this file>
"""

from __future__ import annotations

import math
import corpus
import word_parts
from collections import Counter, defaultdict

GALLOWS = ("k", "t", "p", "f")
BENCH = ("ch", "sh")
RING_4 = [("m", "aiin"), ("171", "ar"), ("y", "dar"), ("dar", "teodar"), ("teodar", "otodal"), ("otodal", "sheky"), ("sheky", "oteeody")]
CENTRE = ["otodaram", "oparairdly", "otardaly", "aralarar", "okeely", "ocfhor", "okear", "arkaldy", "olkeedal"]


def glyphs(word: str) -> tuple[str, ...]:
    return tuple(corpus.GLYPHS.findall(word))


def step(last: str, word: tuple[str, ...], with_q: bool) -> tuple[str, str, str]:
    start, core, ending = word_parts.split(word)
    body = core + ending
    written = "".join(start) or "nothing"
    if not body:
        return "-", written, "silent"
    first = body[0]
    if first in GALLOWS:
        given = "nothing" if last == "o" else "o"
        if with_q and given == "o" and last in ("y", "d", "o") and first in ("k", "t"):
            given = "qo"
    elif first == "a":
        given = "nothing" if last in ("r", "s") else "d"
    elif first in BENCH:
        given = "nothing"
    else:
        return "-", written, "silent"
    return given, written, "fits" if given == written else "misfit"


def main() -> None:
    by_line: dict[tuple[str, str, str], list] = defaultdict(list)
    for token in corpus.tokens():
        if "?" not in token.written and token.written:
            by_line[(token.kind, token.page, token.locus)].append(token)
    print("=== step 3 on other kinds of text ===")
    for kinds, name in (("C", "texts in circles"), ("R", "texts on rays"), ("P", "text of paragraphs")):
        for with_q in (False, True):
            tally = Counter()
            for (kind, page, _), found in by_line.items():
                if kind not in kinds or page == "f57v":
                    continue
                found.sort(key=lambda token: token.place)
                words = [glyphs(token.written) for token in found]
                for before, word in zip(words, words[1:]):
                    tally[step(before[-1], word, with_q)[2]] += 1
            spoken = tally["fits"] + tally["misfit"]
            print(f"  {name:20} {'with step 4' if with_q else 'step 3 alone'}: fits {tally['fits']} of {spoken} ({100 * tally['fits'] / spoken:.1f} %); silent {tally['silent']}")

    print("\n=== ring 4 of the wheel, what stands before and the word ===")
    for before, word in RING_4:
        last = glyphs(before)[-1] if not before[0].isdigit() else "nothing"
        print(f"  {before:8} {word:9} {step(last, glyphs(word), False)}")
    print("\n=== the centre: nothing stands before an inscription (okear stands behind ocfhor) ===")
    for word in CENTRE:
        start, core, ending = word_parts.split(glyphs(word))
        print(f"  {word:11} begins with {word[0]}; beginning {''.join(start) or 'nothing':8} body {''.join(core + ending)}")
    print("  begin with o:", sum(word[0] == "o" for word in CENTRE), "of", len(CENTRE))

    print("\n=== closed ends dealt inside one leaf ===")
    cases = {
        "f66r, closed as the report (7), signs y c 172 195 f p (12 lines of 32)": (32, 12, 7, 7),
        "f66r, closed as the project (6, without okedals)": (32, 12, 6, 6),
        "f66r, pairing B (otam beside o): 6 of 7 closed on 11 lines": (32, 11, 7, 6),
        "f49v, e and the curl not in the row: 4 closed, all on 8 lines of 26": (26, 8, 4, 4),
        "f49v, the same with f49v.38 read qokd: 3 closed on 8 lines": (26, 8, 3, 3),
        "f49v, e as c and the curl as 172 (report): 4 closed, all on 15 lines of 26": (26, 15, 4, 4),
        "f49v, report reading, f49v.38 read qokd: 3 closed on 15 lines": (26, 15, 3, 3),
        "both leaves, report reading: 11 on 27 of 58": (58, 27, 11, 11),
        "both leaves, e and the curl not in the row: 11 on 20 of 58": (58, 20, 11, 11),
        "both leaves, project closed (7), e and curl not in the row: 7 on 20 of 58": (58, 20, 7, 7),
        "both leaves, f49v.38 read qokd, e and curl not in the row: 10 on 20 of 58": (58, 20, 10, 10),
    }
    for name, (lines, marked, closed, inside) in cases.items():
        p = sum(math.comb(marked, x) * math.comb(lines - marked, closed - x) for x in range(inside, min(closed, marked) + 1)) / math.comb(lines, closed)
        print(f"  {name}: {p:.2e}")

    print("\n=== lines whose last word can be closed (ends in r, l or in a closed form), both leaves ===")
    for name, (closable_marked, closed_marked, closable_other, closed_other) in {
        "e and the curl not in the row": (14, 11, 11, 0),
        "reading of the report (e as c, curl as 172)": (15, 11, 10, 0),
        "e and curl not in the row, f49v.38 read qokd": (13, 10, 11, 0),
    }.items():
        total, closed = closable_marked + closable_other, closed_marked + closed_other
        p = sum(math.comb(closable_marked, x) * math.comb(closable_other, closed - x) for x in range(closed_marked, min(closed, closable_marked) + 1)) / math.comb(total, closed)
        print(f"  {name}: closed {closed_marked} of {closable_marked} with a sign of the end or middle, {closed_other} of {closable_other} with another; dealt among the {total} such lines: {p:.2e}")


if __name__ == "__main__":
    main()
