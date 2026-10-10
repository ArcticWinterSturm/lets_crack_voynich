"""
Shared pieces of the lens 'lepidlo': the seam table, the undoing of the seam rule and the cut of a rest.

The seam table is the one of scripts/f57v_mark_readings.py and data/kolo_cteni_2026-10-10/hlavni/glue_off.py:
bucket form of the paragraph text, hands 1, 2 and 3, free variants merged (t as k, f as p, sh as ch, runs of i
as one i). A cell is (last glyph of the word before, first glyph of the rest of the word) and holds how often
each start (qo, o, q, d, y, s, nic) is written there.

Undoing by hand, as a reader with the table would do it:
    1. cut the word into start and rest (word_parts: the start is qo, o, q, d, y or s when something follows)
    2. look at the last sign of the word before and at the first sign of the rest; the table names one start
    3. the written start is the named one: it is glue, drop it          (verdict "glue")
       the written start is another one: drop it and note it          (verdict "noted")
       the word has no start and the table names none: nothing to do   (verdict "bare")
       the word has no start and the table names one: note the gap     (verdict "missing")
       the cell has fewer than FLOOR pairs in the text: drop, no word  (verdict "unknown")
    4. the first word of a line has no word before it: its start is dropped and marked (verdict "first")

A rest is cut by the pattern of scripts/slot_rings.py without its first place:
    head (bench, tall sign, second bench), run of e, tail (a/o, strokes, d, closing sign, y).
"""

from __future__ import annotations

import re
import corpus
import metrics
import word_parts
from collections import Counter

FLOOR = 5
BARE = "nic"
REST = re.compile(r"^((?:ch|sh)?(?:ckh|cth|cph|cfh|k|t|p|f)?(?:ch|sh)?)(e{0,3})((?:o|a)?i{0,3}d?(?:n|r|l|m|s)?y?)$")
RING1 = "[v] saly soeos [vs] [ar] okees [o] [d] soefchees [l] [m] sos okey defo [f] [o] rkedam [sh] ofol sar ddal yty [s] [y] daiir otey dshdy dkals oty pchchy [a] [r] opaiin dal karody [v] [r] okeey daram qokar okal okal [d] [o] [l] shkeal dydas [o] [k] sher saiin"
RING3 = "daiin otey ofchey shes [o] [d] okeeod [l] [o] lkeeol dkedar [yf] aros [s] [y] chedaiin [k] eeety [x] deeodal [vo] tchor [sh] kedar dal [172] daiin aiin otal daro [v]"
RING4 = "[o] [v] [l] [r] [m] aiin [d] [170] [c] [f] [s] [y] [l] [k] [x] [l] [r] [171] [ar] [o] [r?] [y] [t] [l] [s] [d] [y] dar teodar otodal sheky oteeody [x] [s] [l]"
RING3_FIRST_HALF = "daiin otey ofchey shes [o] [d] okeeod [l] [o] lkeeol dkedar [yf] aros [s] [y] chedaiin [k] eeety"
RING3_SECOND_HALF = "[x] deeodal [vo] tchor [sh] kedar dal [172] daiin aiin otal daro [v]"
OPENINGS = {
    "f57v ring 3": "daiin otey ofchey shes",
    "f66r.50": "pdaiin oteedy opchedy chap chefchy shddy ypches cholpchd okedals",
    "f86v5.7": "pdaiin qoteedy opchey qopor otol kshdy qopcheey shdar fchcfhy",
}
LINE_51 = "sair shekey qokeedar okal okedy qokeedy qokal okedy qokshd"

Word = tuple[str, ...]


def seam_table(hands: str = "123") -> dict[tuple[str, str], Counter]:
    text = corpus.paragraphs(metrics.LAYERS["bucket"] + ("merged",), hands=hands)
    starts: dict[tuple[str, str], Counter] = {}
    for paragraph in text:
        for line in paragraph:
            for before, word in zip(line, line[1:]):
                if len(before) > 1 and len(word) > 1:
                    start, first = shape(word)
                    starts.setdefault((before[-1], first), Counter())[start] += 1
    return starts


def shape(word: Word) -> tuple[str, str]:
    start, core, ending = word_parts.split(word)
    rest = core + ending
    return "".join(start) or BARE, rest[0] if rest else "-"


def merged(written: str) -> Word:
    return (written,) if any(char.isdigit() for char in written) else corpus.glyphs_of(written, True)


def raw(written: str) -> Word:
    return (written,) if any(char.isdigit() for char in written) else corpus.glyphs_of(written, False)


def start_and_rest(written: str) -> tuple[str, str]:
    """
    The written start of a word and what is left, both as written (not merged).
    """
    start, core, ending = word_parts.split(raw(written))
    return "".join(start), "".join(core + ending)


def named(table: dict[tuple[str, str], Counter], end: str, written: str) -> tuple[str | None, float, int]:
    """
    The start the table names after this end before this word, its share and the size of the cell.
    """
    _, first = shape(merged(written))
    cell = table.get((merged(end)[-1], first), Counter())
    total = sum(cell.values())
    if total < FLOOR:
        return None, 0.0, total

    best, times = cell.most_common(1)[0]
    return best, times / total, total


def undo(table: dict[tuple[str, str], Counter], end: str | None, written: str) -> Undone:
    start, rest = start_and_rest(written)
    if end is None:
        return Undone(written, start, rest, None, 0.0, 0, "first")

    best, share, total = named(table, end, written)
    cell = table.get((merged(end)[-1], shape(merged(written))[1]), Counter())
    own = cell[start or BARE] / total if total else 0.0
    if best is None:
        return Undone(written, start, rest, None, own, total, "unknown")

    if (start or BARE) == best:
        return Undone(written, start, rest, best, own, total, "glue" if start else "bare")

    return Undone(written, start, rest, best, own, total, "noted" if start else "missing")


def items(ring: str) -> list[tuple[str, bool]]:
    """
    The items of a ring in order, each with whether it is a mark.
    """
    return [(token.strip("[]"), token.startswith("[")) for token in ring.split()]


def cut_rest(rest: str) -> tuple[str, str, str] | None:
    """
    Head, run of e and tail of a rest; None when the rest does not go into the pattern.
    """
    found = REST.match(rest)
    return (found.group(1), found.group(2), found.group(3)) if found else None


def dress_off(rest: str) -> str:
    """
    A rest with the free forms of the project brought together: t as k, f as p, sh as ch, cth as ckh, cfh as
    cph, a run of strokes as one stroke.
    """
    return "".join(merged(rest))


class Undone:
    def __init__(self, written: str, start: str, rest: str, best: str | None, own: float, total: int, verdict: str) -> None:
        self.written, self.start, self.rest, self.best, self.own, self.total, self.verdict = written, start, rest, best, own, total, verdict

    def shown(self) -> str:
        """
        The rest with what was done to the word: a bare rest when the start was glue or there was none,
        (x!) a start the table does not name, (-x) a start the table names and the word lacks, (x?) a start
        in a cell too small to say, (x^) the start of a first word.
        """
        mark = {"glue": "", "bare": "", "noted": f"({self.start}!)", "missing": f"(-{self.best})", "unknown": f"({self.start}?)" if self.start else "", "first": f"({self.start}^)" if self.start else ""}[self.verdict]
        return f"{self.rest or '0'}{mark}"
