"""
Does the scribe start again after a drawing as he does at the start of a line? (RemoteFox, 5 Oct 2026)

A third of the lines of the herbal pages are broken by a drawing: the text stops, the plant stands in the way,
the text goes on behind it (the transliteration writes <-> there). The first word of a line is special: it
begins with d, y or s twice as often as a word inside the line, and it is written once more often (FAKTA A21,
A25, A20). If that belongs to the left margin (an ornament, a mark in the margin), the first word behind a
drawing is an ordinary inside word. If it belongs to every start of writing (the device or the habit starts
from rest whenever the pen was lifted for long), the word behind a drawing looks like the first word of a line.

Every word of the text of paragraphs, as written, is put in one of five places: first of a line (first lines
of paragraphs apart), first behind a drawing, inside, last before a drawing, last of a line. For each place:
the share of words beginning with d, y or s, with q or o, written once in the whole text, ending in m, ending
in ly or ry. By hand, and for the broken lines alone (their inside words are the fair comparison: same pages,
same scribe). In brackets the distance of "first behind a drawing" from the inside words of the same lines
when the words of each piece of a line are shuffled, SHUFFLES times.

The first glyph is the first glyph of the script (lines.GLYPHS), so a word in sh does not count as a word in s;
the first version tested the first letter of the transliteration and gave 50 / 47 / 27 % where this gives
42 / 48 / 16 % (review docs/pozorovani/recenze_2026-10-06_b.md, finding 3). The first lines of paragraphs are
those the corpus marks as opening one, not only the lines with the mark @. A break is <-> or <~>.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/drawing_restart.py > drawing_restart_run.txt
"""

from __future__ import annotations

import re
import random
import corpus
import statistics
from lines import GLYPHS
from pathlib import Path
from collections import Counter

SOURCE = Path("ZL3b-n.txt")
LOCUS = re.compile(r"<(f\w+)\.(\d+),[@+=*]P\d*>\s+(.*)")
BREAK = re.compile(r"<->|<~>")
NOT_TEXT = re.compile(r"<[%$]>|<!.*?>|\{[^}]*\}|@\d+;|[\[\]?*]")
PLACES = ("first of a line", "first behind a drawing", "inside", "last before a drawing", "last of a line")
SHUFFLES = 200
MEASURES = {
    "d y s first": lambda word, counts: first_glyph(word) in ("d", "y", "s"),
    "q o first": lambda word, counts: first_glyph(word) in ("q", "o"),
    "once": lambda word, counts: counts[word] == 1,
    "ends m": lambda word, counts: word.endswith("m"),
    "ends ly ry": lambda word, counts: word.endswith(("ly", "ry")),
}

Line = tuple[str, bool, list[list[str]]]


def main() -> None:
    tokens = list(corpus.tokens())
    hands = {token.page: token.hand for token in tokens}
    lines = read_lines({(token.page, token.locus) for token in tokens if token.opens})
    counts = Counter(word for _, _, pieces in lines for piece in pieces for word in piece)
    rng = random.Random(5)
    for label, wanted in (("all hands", "12345-"), ("hand 1", "1"), ("hand 2", "2"), ("hand 3", "3")):
        mine = [line for line in lines if hands.get(line[0], "-") in wanted]
        broken = [line for line in mine if len(line[2]) > 1]
        print(f"\n{label}: {len(mine)} lines, {len(broken)} broken by a drawing")
        print(f"  {'place':<34}{'words':>7}" + "".join(f"{name:>13}" for name in MEASURES))
        show("", placed(mine), counts)
        show("broken lines: ", {place: words for place, words in placed(broken).items() if place in ("first behind a drawing", "inside")}, counts)
        real = shares(placed(broken)["first behind a drawing"], counts)
        mixed = [shares(placed([(page, opens, [rng.sample(piece, len(piece)) for piece in pieces]) for page, opens, pieces in broken])["first behind a drawing"], counts) for _ in range(SHUFFLES)]
        print(f"  {'first behind a drawing, against the pieces shuffled':<41}" + "".join(f"{(real[name] - statistics.fmean(m[name] for m in mixed)) / (statistics.pstdev(m[name] for m in mixed) or 1e-9):>+13.1f}" for name in MEASURES))


def read_lines(opening: set[tuple[str, str]]) -> list[Line]:
    lines = []
    for raw in SOURCE.read_text(encoding="utf-8").splitlines():
        found = LOCUS.match(raw)
        if not found:
            continue

        pieces = [[word for word in re.split(r"[.,]", NOT_TEXT.sub("", piece)) if word] for piece in BREAK.split(found.group(3))]
        pieces = [piece for piece in pieces if piece]
        if pieces:
            lines.append((found.group(1), (found.group(1), found.group(2)) in opening, pieces))
    return lines


def placed(lines: list[Line]) -> dict[str, list[str]]:
    places: dict[str, list[str]] = {place: [] for place in PLACES}
    for _, opens, pieces in lines:
        for k, piece in enumerate(pieces):
            for j, word in enumerate(piece):
                if j == 0 and k == 0:
                    if not opens:
                        places["first of a line"].append(word)
                elif j == 0:
                    places["first behind a drawing"].append(word)
                elif j == len(piece) - 1:
                    places["last of a line" if k == len(pieces) - 1 else "last before a drawing"].append(word)
                else:
                    places["inside"].append(word)
    return places


def first_glyph(word: str) -> str:
    return GLYPHS.findall(word)[0]


def shares(words: list[str], counts: Counter) -> dict[str, float]:
    return {name: sum(1 for word in words if test(word, counts)) / max(len(words), 1) for name, test in MEASURES.items()}


def show(prefix: str, places: dict[str, list[str]], counts: Counter) -> None:
    for place, words in places.items():
        found = shares(words, counts)
        print(f"  {prefix + place:<34}{len(words):>7}" + "".join(f"{found[name]:>13.1%}" for name in MEASURES))


if __name__ == "__main__":
    main()
