"""
If every line is a unit of its own, how does it fit the width of the page?

Recipes section only (full-width text, no drawings breaking the lines), paragraph
lines except the last one of each paragraph. Measured: spread of line length in
glyphs and in words, word length and ending by position in the line.

Controls on Italian: typeset to the same width in glyphs (length fixed by the page),
and one clause per line (length set by the language).

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/line_shape.py
"""

from __future__ import annotations

import re
import statistics
from pathlib import Path
from variants import merge
from collections import Counter
from variants import FREE_VARIANTS
from q_marker import LOCUS
from q_marker import PAGE_VAR
from q_marker import tokenize
from q_marker import PAGE_HEADER
from markov_match import plain_words

GLYPHS = re.compile(r"c[ktpf]h|ch|i+|.")

Word = tuple[str, ...]
Line = list[Word]


def main() -> None:
    voynich = recipe_lines()
    width = round(statistics.mean(glyph_count(line) for line in voynich))
    text = Path("italian_boccaccio.txt").read_text()
    texts = {
        "Voynich recipes": voynich,
        "Italian typeset": typeset([tuple(w) for w in plain_words(text)], width)[: len(voynich)],
        "Italian clause": [line for line in clause_lines(text) if len(line) > 1][: len(voynich)],
    }

    print(f"== line length (lines: Voynich {len(voynich)}, target width {width} glyphs incl. spaces)")
    for name, lines in texts.items():
        glyphs = [glyph_count(line) for line in lines]
        words = [len(line) for line in lines]
        print(
            f"  {name:<18} glyphs {statistics.mean(glyphs):5.1f} ± {statistics.stdev(glyphs):4.1f}"
            f" (cv {statistics.stdev(glyphs) / statistics.mean(glyphs):.2f})"
            f"   words {statistics.mean(words):4.1f} ± {statistics.stdev(words):3.1f}"
        )

    print("\n== word length in glyphs by position in the line")
    for name, lines in texts.items():
        cells = [statistics.mean(len(w) for w in words) for words in by_position(lines)]
        print(f"  {name:<18}" + "".join(f"{label:>9} {c:4.2f}" for label, c in zip(("first", "second", "middle", "last"), cells)))

    print("\n== most common final glyph by position in the line (share)")
    for name, lines in texts.items():
        cells = []
        for words in by_position(lines):
            finals = Counter(w[-1] for w in words)
            cells.append(", ".join(f"{g} {c / len(words):.0%}" for g, c in finals.most_common(4)))
        print(f"  {name}")
        for label, cell in zip(("first", "second", "middle", "last"), cells):
            print(f"    {label:<7} {cell}")


def recipe_lines() -> list[Line]:
    """
    Paragraph lines of the recipes (stars) section, without the last line of each paragraph.
    """
    variants = dict(FREE_VARIANTS, sh="ch")
    lines: list[tuple[Line, bool]] = []
    section = None
    for raw in Path("ZL3b-n.txt").read_text(encoding="latin-1").splitlines():
        header = PAGE_HEADER.match(raw)
        if header:
            section = dict(PAGE_VAR.findall(header.group(2))).get("I")
            continue

        locus = LOCUS.match(raw)
        if not locus or locus.group(4) != "P" or section != "S":
            continue

        text = locus.group(6)
        words = [tuple(GLYPHS.findall(merge(w, variants))) for w in tokenize(text) if "?" not in w]
        if words and "?" not in text and "<->" not in text:
            lines.append((words, "<$>" in text))

    return [words for words, paragraph_end in lines if not paragraph_end]


def glyph_count(line: Line) -> int:
    return sum(len(w) for w in line) + len(line) - 1


def typeset(words: list[Word], width: int) -> list[Line]:
    lines, line = [], []
    for word in words:
        if line and glyph_count(line + [word]) > width:
            lines.append(line)
            line = []
        line.append(word)

    return lines


def clause_lines(text: str) -> list[Line]:
    return [[tuple(w) for w in plain_words(chunk)] for chunk in re.split(r"[.;:?!,]", text)]


def by_position(lines: list[Line]) -> tuple[list[Word], list[Word], list[Word], list[Word]]:
    long_lines = [line for line in lines if len(line) >= 5]
    return (
        [line[0] for line in long_lines],
        [line[1] for line in long_lines],
        [w for line in long_lines for w in line[2:-1]],
        [line[-1] for line in long_lines],
    )


if __name__ == "__main__":
    main()
