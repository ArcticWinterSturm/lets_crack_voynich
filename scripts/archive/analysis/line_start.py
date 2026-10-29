"""
How does a line begin: with a word that has its beginning, or with a bare one? (RemoteFox, 4 Oct 2026)

An extra glyph can be taken off the first word of a quarter of the lines (FAKTA A21), which looks like an
ornament put on at random. A person does not decorate at random: all of them, none, or most. Counted the other
way round, on the words as written: what stands at the place where a word may have its beginning (q, o, d, y, s;
word_parts.parts)? Every word of the text of paragraphs, in lines of at least LEAST words, is one of:

beginning   the word has a beginning,
tall        it has none and starts with a tall glyph (t k p f and their benches),
bare        it has none and starts with ch or sh, with a, or with something else.

By the place of the word in the line (first, second, inside, last; the first word of a paragraph apart) and,
for the first word of a line, by hand.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/line_start.py > line_start_run.txt
"""

from __future__ import annotations

import corpus
from lines import GLYPHS
from word_parts import parts
from collections import Counter

LEAST = 4
HANDS = "123"
TALL = {"t", "k", "p", "f", "cth", "ckh", "cph", "cfh"}
KINDS = ("beginning", "tall", "bare ch/sh", "bare a", "bare other")
PLACES = ("inside the line", "first of a line", "second of a line", "last of a line", "first of a paragraph")


def main() -> None:
    lines: dict[tuple[str, str], list] = {}
    for token in corpus.tokens():
        if token.kind == "P" and token.noise == "-":
            lines.setdefault((token.page, token.locus), []).append(token)

    places = {place: Counter() for place in PLACES}
    hands = {hand: Counter() for hand in HANDS}
    for line in lines.values():
        if len(line) < LEAST:
            continue

        first = line[0]
        places["first of a paragraph" if first.opens else "first of a line"][kind_of(first.written)] += 1
        places["second of a line"][kind_of(line[1].written)] += 1
        places["last of a line"][kind_of(line[-1].written)] += 1
        for token in line[2:-1]:
            places["inside the line"][kind_of(token.written)] += 1
        if not first.opens and first.hand in hands:
            hands[first.hand][kind_of(first.written)] += 1

    print(f"{'':<26}" + "".join(f"{kind:>12}" for kind in KINDS) + f"{'words':>8}")
    for label, seen in [*places.items(), *((f"first of a line, hand {hand}", seen) for hand, seen in hands.items())]:
        whole = sum(seen.values())
        print(f"{label:<26}" + "".join(f"{seen[kind] / whole:>12.0%}" for kind in KINDS) + f"{whole:>8}")


def kind_of(word: str) -> str:
    glyphs = tuple(GLYPHS.findall(word))
    if "".join(parts(glyphs)[0]).strip("-"):
        return "beginning"

    if glyphs[0] in TALL:
        return "tall"
    return "bare ch/sh" if glyphs[0] in ("ch", "sh") else "bare a" if glyphs[0] == "a" else "bare other"


if __name__ == "__main__":
    main()
