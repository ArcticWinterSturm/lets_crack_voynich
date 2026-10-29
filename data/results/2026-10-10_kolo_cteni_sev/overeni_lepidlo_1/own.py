"""
The proposal 'lepidlo' applied by a second pair of hands: the seam table of the premise and the undoing of a
start, written from the text of the proposal, not taken from the reader's glue.py.

Table    Bucket form of the paragraph text, the given hands, free variants merged (t as k, f as p, sh as ch,
         cth as ckh, cfh as cph, a run of strokes as one stroke). Pairs of neighbouring words of one line, both
         longer than one glyph. A cell is (last glyph of the word before, first glyph of the rest of the word)
         and holds how often each start stands there; a cell with fewer than FLOOR pairs names nothing.
Steps    2 cut the start (word_parts: qo, o, q, d, y, s when something follows), 3 the cell names a start,
         4 the written start is dropped whether named or not and noted when it is not the named one,
         5 the first word of a line is dropped and marked without a check, 6 on a ring a mark is the end of a
         word. Step 1 (the paragraph letter) is left to the caller: the proposal applies it by hand.
Nine     The table as the proposal words it, nine lines by the first sign of the rest, is NINE_LINES below,
         taken down literally; where it says 'none or o' both are let through.
"""

from __future__ import annotations

import corpus
import metrics
import word_parts
from collections import Counter
from dataclasses import dataclass

FLOOR = 5
NONE = "nic"
BENCHES = ("ch", "ckh", "cph")
NINE_LINES = {
    "k": {"y": ("qo",), "n": ("o",), "r": ("o",), "s": ("o",), "l": (NONE, "o"), "o": (NONE,), "d": ("qo",)},
    "p": {"*": ("o",), "o": (NONE,)},
    "a": {"y": ("d",), "n": ("d",), "l": ("d",), "o": ("d",), "r": (NONE,), "s": (NONE,), "d": (NONE,)},
    "o": {"*": ("d",)},
    "l": {"n": ("o",), "r": ("o",), "l": ("o",), "s": ("o",), "y": (NONE,), "o": (NONE,)},
    "r": {"n": ("o",), "r": ("o",), "l": ("o",), "s": ("o",), "y": (NONE,), "o": (NONE,)},
    "y": {"*": ("d",)},
    "d": {"*": ("o",), "y": ("qo",)},
    "e": {"y": ("qo",)},
}

Word = tuple[str, ...]
Table = dict[tuple[str, str], Counter]


def seam_table(hands: str = "123", stack: str = "bucket", without: frozenset[str] = frozenset(), merged: bool = True) -> Table:
    """
    The table counted on the paragraph text of the hands, without the pages named.
    """
    table: Table = {}
    for line in text_lines(hands, stack, without, merged):
        for before, word in zip(line, line[1:]):
            if len(before) < 2 or len(word) < 2:
                continue

            start, first, _ = shape(word)
            table.setdefault((before[-1], first), Counter())[start] += 1
    return table


def text_lines(hands: str, stack: str = "bucket", without: frozenset[str] = frozenset(), merged: bool = True) -> list[list[Word]]:
    layers = metrics.LAYERS[stack] + (("merged",) if merged else ())
    pages = frozenset(token.page for token in corpus.tokens()) - without if without else None
    return [line for paragraph in corpus.paragraphs(layers, hands=hands, pages=pages) for line in paragraph]


def shape(word: Word) -> tuple[str, str, Word]:
    """
    The start of a word (NONE when it has none), the first glyph of its rest ('-' when nothing is left) and
    the rest.
    """
    start, core, ending = word_parts.split(word)
    rest = core + ending
    return "".join(start) or NONE, rest[0] if rest else "-", rest


def glyphs(written: str, merged: bool) -> Word:
    return (written,) if any(char.isdigit() for char in written) else corpus.glyphs_of(written, merged)


def named_by_cells(table: Table, end: str, first: str) -> tuple[str, ...] | None:
    """
    The start the full table names in a cell (its commonest one), None when the cell is too small.
    """
    cell = table.get((end, first), Counter())
    if sum(cell.values()) < FLOOR:
        return None

    return (cell.most_common(1)[0][0],)


def named_by_nine_lines(end: str, first: str, benches: tuple[str, ...] = BENCHES) -> tuple[str, ...] | None:
    """
    The start the nine lines of the proposal name, None where they name nothing.
    """
    if first in benches:
        return (NONE,)

    line = NINE_LINES.get(first)
    if line is None:
        return None

    return line.get(end, line.get("*"))


def undo_word(namer, end: str | None, written: str) -> Undone:
    """
    One written word after the word (or mark) 'end'; end None is the first word of a line.
    """
    start, _, rest = shape(glyphs(written, False))
    start = "" if start == NONE else start
    rest_written = "".join(rest)
    if end is None:
        return Undone(written, start, rest_written, None, "first")

    _, first, _ = shape(glyphs(written, True))
    names = namer(glyphs(end, True)[-1], first)
    if names is None:
        return Undone(written, start, rest_written, None, "unknown")

    if (start or NONE) in names:
        return Undone(written, start, rest_written, names, "glue" if start else "bare")

    return Undone(written, start, rest_written, names, "noted" if start else "missing")


def undo_line(namer, words: list[str]) -> list[Undone]:
    return [undo_word(namer, words[place - 1] if place else None, word) for place, word in enumerate(words)]


def undo_ring(namer, ring: str) -> list[tuple[str, bool, Undone]]:
    """
    Every word of a ring with the item before it (a mark in square brackets or a word) taken as the end; the
    ring is closed, so the first item follows the last. Returns (item before, it is a mark, the word undone).
    """
    listed = [(token.strip("[]"), token.startswith("[")) for token in ring.split()]
    out = []
    for place, (item, is_mark) in enumerate(listed):
        if is_mark or len(glyphs(item, False)) < 2:
            continue

        before, before_is_mark = listed[place - 1]
        out.append((before, before_is_mark, undo_word(namer, before, item)))
    return out


def fits(undone: list[Undone]) -> tuple[int, int]:
    """
    How many words carry the named start or rightly none, of how many that were checked.
    """
    checked = [one for one in undone if one.verdict in ("glue", "bare", "noted", "missing")]
    return sum(one.verdict in ("glue", "bare") for one in checked), len(checked)


@dataclass
class Undone:
    written: str
    start: str
    rest: str
    names: tuple[str, ...] | None
    verdict: str

    def shown(self) -> str:
        """
        The rest with the mark of the proposal: (x!) a written start the table does not name, (-x) a named
        start the word lacks, (x^) the start of a first word, (x?) a start in a cell too small.
        """
        if self.verdict == "noted":
            return f"{self.rest}({self.start}!)"

        if self.verdict == "missing":
            return f"{self.rest}(-{self.names[0]})"

        if self.verdict == "first" and self.start:
            return f"{self.rest}({self.start}^)"

        if self.verdict == "unknown" and self.start:
            return f"{self.rest}({self.start}?)"

        return self.rest or "0"
