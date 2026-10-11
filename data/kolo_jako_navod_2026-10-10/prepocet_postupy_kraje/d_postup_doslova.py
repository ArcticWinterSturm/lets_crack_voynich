"""
Procedure 1 of the report "postupy" (the gluer of edges) run literally, word by word, and the closing rule of
procedures 1 and 2 on the lines whose last word can be closed.

Steps as written in the report:
  3  before a gallows o (after -o nothing); before a d (after -r and -s nothing); before a bench nothing.
     When nothing stands: s or d before a, d before sh, y before t, t or p before a bench.
  4  in lines only: when -y, -d, -o or nothing stands before the word and the body begins with k, q is put
     before the o.
  5  the last word of a line that ends in -r or -l is closed (m for r, or y after l, r).
The body of a word is the word without its beginning (word_parts.split: qo o q d y s). Nothing is merged:
"k" of step 4 is read once as k alone and once as k or t; "t" of step 3 once as t and once as t or k.
A word whose body begins with anything else (e, o, l, r, d, y, a gallows inside a bench) is one the steps do
not speak about. Words as written, uncertain spaces cut (label_pages).

Run from data/: PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python <this file>
"""

from __future__ import annotations

import re
import corpus
import word_parts
import label_pages
from collections import Counter, defaultdict

GALLOWS = ("k", "t", "p", "f")
BENCH = ("ch", "sh")
INSIDE_BENCH = ("ckh", "cth", "cph", "cfh")
SHOWN = ("f66r.52", "f66r.53", "f49v.2", "f49v.4")
CLOSED = ("m", "g", "ls", "ly", "ry")
END_OR_MIDDLE = {"y", "c", "172", "195", "f", "p"}
REPORT_ALSO = {"e", "140"}


def inner(before: tuple[str, ...], word: tuple[str, ...], wide: bool) -> tuple[str, str, str]:
    """
    What the steps give for a word that stands behind another: (given, written, verdict).
    """
    start, core, ending = word_parts.split(word)
    body = core + ending
    written = "".join(start) or "nothing"
    if not body:
        return "-", written, "silent"

    last, first = before[-1], body[0]
    if first in GALLOWS:
        given = "nothing" if last == "o" else "o"
        if given == "o" and last in ("y", "d", "o") and (first == "k" or (wide and first == "t")):
            given = "qo"
    elif first == "a":
        given = "nothing" if last in ("r", "s") else "d"
    elif first in BENCH:
        given = "nothing"
    else:
        return "-", written, "silent"
    return given, written, "fits" if given == written else "misfit"


def first_word(word: tuple[str, ...], opens: bool, wide: bool) -> tuple[str, str, str]:
    """
    What the steps give for the first word of a line: nothing stands before it. A t or a p right before a
    bench is the sign of the steps itself ("t or p before a bench"; with wide also k and f); before sh the
    steps name d as well, either counts. The sign of a paragraph (p t k f) is taken off the first word of a
    paragraph before the rest is looked at.
    """
    signs = GALLOWS if wide else ("t", "p")
    if len(word) > 1 and word[0] in GALLOWS and word[1] in BENCH:
        return "t/p", word[0], "fits" if word[0] in signs else "misfit"

    sign = ""
    if opens and word[0] in GALLOWS and len(word) > 1:
        sign, word = word[0], word[1:]
    start, core, ending = word_parts.split(word)
    body = core + ending
    written = (sign + ":" if sign else "") + ("".join(start) or "nothing")
    if not body:
        return "-", written, "silent"

    first = body[0]
    if first == "a":
        given = ("s", "d")
    elif first == "sh":
        given = ("d",)
    elif first == "t" or (wide and first == "k"):
        given = ("y",)
    elif first == "ch":
        return "t/p", written, "misfit"
    else:
        return "-", written, "silent"
    return "/".join(given), written, "fits" if "".join(start) in given else "misfit"


def lines_of(page: label_pages.Page) -> list[tuple[str, list[tuple[str, ...]]]]:
    return [(line.locus, line.words) for line in page.lines if line.kind.startswith("P") and line.words]


def paragraph_starts() -> set[str]:
    starts = set()
    for raw in open("ZL3b-n.txt", encoding="latin-1"):
        found = re.match(r"<(f\w+\.\d+),", raw)
        if found and "<%>" in raw:
            starts.add(found[1])
    return starts


def main() -> None:
    pages = label_pages.read()
    opens = paragraph_starts()

    print("=== word by word ===")
    for locus in SHOWN:
        page = pages[locus.split(".")[0]]
        words = next(found for name, found in lines_of(page) if name == locus)
        print(f"\n{locus}: {' '.join(''.join(word) for word in words)}")
        given, written, verdict = first_word(words[0], locus in opens, False)
        wide = first_word(words[0], locus in opens, True)
        print(f"  {''.join(words[0]):12} nothing stands; body {body_of(words[0], locus in opens):10} the steps give {given:8} written {written:10} {verdict}" + (f"   (with k as t: give {wide[0]}, {wide[2]})" if wide != (given, written, verdict) else ""))
        for before, word in zip(words, words[1:]):
            given, written, verdict = inner(before, word, False)
            wide = inner(before, word, True)
            print(f"  {''.join(word):12} stands -{before[-1]:3}; body {body_of(word, False):10} the steps give {given:8} written {written:10} {verdict}" + (f"   (with t as k in step 4: give {wide[0]}, {wide[2]})" if wide != (given, written, verdict) else ""))
        print(f"  bodies: {' '.join(body_of(word, at == 0 and locus in opens) for at, word in enumerate(words))}")

    print("\n=== the three leaves with a column: every word ===")
    for name in ("f66r", "f49v", "f76r"):
        for wide in (False, True):
            tally, misfits = Counter(), []
            firsts, first_misfits = Counter(), []
            for locus, words in lines_of(pages[name]):
                given, written, verdict = first_word(words[0], locus in opens, wide)
                firsts[verdict] += 1
                if verdict == "misfit":
                    first_misfits.append(f"{locus.split('.')[1]}:{''.join(words[0])}({given})")
                for before, word in zip(words, words[1:]):
                    given, written, verdict = inner(before, word, wide)
                    tally[verdict] += 1
                    if verdict == "misfit":
                        misfits.append(f"{locus.split('.')[1]}:{''.join(before)[-1]}>{''.join(word)}({given})")
            spoken = tally["fits"] + tally["misfit"]
            print(f"\n  {name}, {'k or t in steps 3 and 4' if wide else 'k alone in step 4, t alone in step 3'}:")
            print(f"    words behind a word: {sum(tally.values())}; the steps speak about {spoken}; fits {tally['fits']} of {spoken}; silent {tally['silent']}")
            print(f"    first words: {sum(firsts.values())}; the steps speak about {firsts['fits'] + firsts['misfit']}; fits {firsts['fits']}; silent {firsts['silent']}")
            if not wide:
                print(f"    misfits behind a word: {' '.join(misfits)}")
            print(f"    misfits of first words: {' '.join(first_misfits)}")

    print("\n=== the same steps on the text of the book (words behind a word, k or t in step 4) ===")
    by_line: dict[tuple[str, str], list] = defaultdict(list)
    for token in corpus.tokens():
        if token.kind == "P" and "?" not in token.written:
            by_line[(token.page, token.locus)].append(token)
    for hands in ("1", "2", "3", "5", "12345"):
        for wide in (False, True):
            tally = Counter()
            for found in by_line.values():
                found.sort(key=lambda token: token.place)
                if found[0].hand not in hands:
                    continue
                words = [tuple(corpus.GLYPHS.findall(token.written)) for token in found]
                for before, word in zip(words, words[1:]):
                    if before and word:
                        tally[inner(before, word, wide)[2]] += 1
            spoken = tally["fits"] + tally["misfit"]
            print(f"  hands {hands:5} {'k or t' if wide else 'k alone'}: fits {tally['fits']} of {spoken} ({100 * tally['fits'] / spoken:.1f} %); silent {tally['silent']} of {sum(tally.values())}")

    print("\n=== step 5 and the margin sign: lines whose last word can be closed ===")
    signs = margin_signs()
    for name in ("f66r", "f49v", "f76r"):
        rows = []
        for locus, words in lines_of(pages[name]):
            last = "".join(words[-1])
            closed = last.endswith(CLOSED)
            can = closed or last.endswith(("r", "l"))
            rows.append((locus, signs.get(locus, "-"), last, closed, can))
        closable = [row for row in rows if row[4]]
        print(f"\n  {name}: {len(rows)} lines; last word closed {sum(row[3] for row in rows)}; last word in -r or -l left open {sum(row[4] and not row[3] for row in rows)}")
        print("    step 5 alone (close every last word in -r or -l): closed " + f"{sum(row[3] for row in closable)} of {len(closable)}")
        for label, marked in (("sign y c 172 195 f p", END_OR_MIDDLE), ("the same and e, 140 (reading of the report)", END_OR_MIDDLE | REPORT_ALSO)):
            inside = [row for row in closable if row[1] in marked]
            outside = [row for row in closable if row[1] not in marked and row[1] != "-"]
            none = [row for row in closable if row[1] == "-"]
            print(f"    {label}: closed {sum(row[3] for row in inside)} of {len(inside)}; another sign: closed {sum(row[3] for row in outside)} of {len(outside)}; no sign beside the line: closed {sum(row[3] for row in none)} of {len(none)}")
            print(f"       open with a sign of the end or middle: {[(row[0], row[1], row[2]) for row in inside if not row[3]]}")
            print(f"       closed with another sign: {[(row[0], row[1], row[2]) for row in outside if row[3]]}; closed with no sign: {[(row[0], row[2]) for row in none if row[3]]}")
        if name == "f76r":
            print("    every line of f76r with a sign beside it: " + ", ".join(f"{row[0]} {row[1]} {row[2]}{'*' if row[3] else ''}" for row in rows if row[1] != "-"))
            print("    closed lines of f76r: " + ", ".join(f"{row[0]} {row[2]}" for row in rows if row[3]))


def body_of(word: tuple[str, ...], opens: bool) -> str:
    if opens and word[0] in GALLOWS and len(word) > 1:
        word = word[1:]
    start, core, ending = word_parts.split(word)
    return "".join(core + ending) or "-"


def margin_signs() -> dict[str, str]:
    """
    The sign beside a line: f66r by the pairing of the project (f66r_figure.paired_off), f49v and f76r by the
    transliteration (a locus of one sign and the line of text right behind it).
    """
    import f66r_figure as leaf

    rows = leaf.read_rows()
    column = [row.text.replace("@", "").replace(";", "") for row in rows["znak"]]
    loci = [f"f66r.{number}" for number in range(50, 82)]
    signs = {loci[line]: column[sign] for sign, line in leaf.paired_off(rows) if sign is not None and line is not None}
    sign = None
    for raw in open("ZL3b-n.txt", encoding="latin-1"):
        found = re.match(r"<(f(?:49v|76r)\.\d+),[^>]*?([LP])[0-9a-z]>\s+(\S+)", raw)
        if not found:
            continue
        if found[2] == "L":
            sign = found[3].replace("@", "").replace(";", "")
        else:
            if sign is not None:
                signs[found[1]] = sign
            sign = None
    return signs


if __name__ == "__main__":
    main()
