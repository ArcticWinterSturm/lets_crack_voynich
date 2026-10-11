"""
Second count of the report 'sev_zbytek': shared pieces, written without looking at the first agent's scripts.

Wheel     The rings as the project reads them: items with angles from f57v_virtual_wheel, which item is a mark
          from the reading given in the task (square brackets).
Shape     A word is start + rest (word_parts.split: start is qo, o, q, d, y, s or nothing); the first glyph of
          the rest is what the seam table is asked about.
Table     starts[(last glyph of the word before, first glyph of the rest)] = Counter of starts, from pairs of
          neighbouring words inside a line, both longer than one glyph.
Merged    t as k, f as p, sh as ch, cth as ckh, cfh as cph, runs of i as one i (the layer "merged"), on the
          wheel too, unless said otherwise.
"""

from __future__ import annotations

import corpus
import metrics
import word_parts
import f57v_reading as reading
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual
from collections import Counter
from dataclasses import dataclass

TALL = ("k", "t", "p", "f")
BENCH = ("ch", "sh")
RINGS = {
    "prstenec1": "[v] saly soeos [vs] [ar] okees [o] [d] soefchees [l] [m] sos okey defo [f] [o] rkedam [sh] ofol sar ddal yty [s] [y] daiir otey dshdy dkals oty pchchy [a] [r] opaiin dal karody [v] [r] okeey daram qokar okal okal [d] [o] [l] shkeal dydas [o] [k] sher saiin",
    "prstenec3": "daiin otey ofchey shes [o] [d] okeeod [l] [o] lkeeol dkedar [yf] aros [s] [y] chedaiin [k] eeety [x] deeodal [vo] tchor [sh] kedar dal [172] daiin aiin otal daro [v]",
    "prstenec4": "[o] [v] [l] [r] [m] aiin [d] [170] [c] [f] [s] [y] [l] [k] [x] [l] [r] [171] [ar] [o] [r] [y] [t] [l] [s] [d] [y] dar teodar otodal sheky oteeody [x] [s] [l]",
}
ROW_CUTS = (304.3, 44.7, 134.1, 219.1)
FLOOR = 5

Word = tuple[str, ...]


@dataclass(frozen=True)
class Item:
    ring: str
    place: int
    text: str
    mark: bool
    start: float
    end: float

    @property
    def middle(self) -> float:
        return (self.start + (self.end - self.start) % 360 / 2) % 360

    def covers(self, angle: float) -> bool:
        return (angle - self.start) % 360 <= (self.end - self.start) % 360


def wheel() -> dict[str, list[Item]]:
    """
    Rings 1, 3, 4 and the row as items; the order and the texts of the task are checked against the virtual wheel.
    """
    drawn = virtual.Wheel(reading.joined(turntable.ring_items()))
    out = {}
    for name, written in RINGS.items():
        standing = drawn.standing(name)
        tokens = written.split()
        if [token.strip("[]") for token in tokens] != [item.text for item in standing]:
            raise ValueError(f"{name}: the reading of the task and the virtual wheel differ: {[token.strip('[]') for token in tokens]} / {[item.text for item in standing]}")

        out[name] = [Item(name, place, item.text, token.startswith("["), item.start, item.end) for place, (token, item) in enumerate(zip(tokens, standing))]
    out[virtual.ROW] = [Item(virtual.ROW, place, item.text, True, item.start, item.end) for place, item in enumerate(drawn.standing(virtual.ROW))]
    return out


def glyphs(text: str, merged: bool = True) -> Word:
    return (text,) if any(char.isdigit() for char in text) else corpus.glyphs_of(text, merged)


def shape(word: Word) -> tuple[str, str]:
    """
    The start of a word ("nic" when it has none) and the first glyph of the rest.
    """
    start, core, ending = word_parts.split(word)
    rest = core + ending
    return "".join(start) or "nic", rest[0] if rest else "-"


def table(lines: list[list[Word]]) -> dict[tuple[str, str], Counter]:
    starts: dict[tuple[str, str], Counter] = {}
    for line in lines:
        for before, after in zip(line, line[1:]):
            if len(before) > 1 and len(after) > 1:
                start, first = shape(after)
                starts.setdefault((before[-1], first), Counter())[start] += 1
    return starts


def pairs_in(starts: dict[tuple[str, str], Counter]) -> int:
    return sum(sum(found.values()) for found in starts.values())


def judged(starts: dict[tuple[str, str], Counter], last: str, word: Word, floor: int = FLOOR):
    """
    None when the table has fewer than floor pairs in the cell; else (fits, tie, share of the start of the
    word, the three commonest starts, pairs). fits: the start of the word is the commonest one, a tie counts.
    """
    start, first = shape(word)
    found = starts.get((last, first), Counter())
    total = sum(found.values())
    if total < floor:
        return None

    top = max(found.values())
    best = sorted(name for name, times in found.items() if times == top)
    said = ", ".join(f"{name} {times}" for name, times in found.most_common(3))
    return start in best, len(best) > 1, found[start] / total, said, total


def paragraph_lines(stack: str = "bucket", hands: str = "123", merged: bool = True) -> list[list[Word]]:
    layers = metrics.LAYERS[stack] + (("merged",) if merged else ())
    return [line for paragraph in corpus.paragraphs(layers, hands=hands) for line in paragraph]


def locus_lines(kinds: str, layers: tuple[str, ...], hands: str | None = None, without: tuple[str, ...] = ("f57v",), pictures: str | None = None) -> dict[tuple[str, str], list[Word]]:
    """
    The loci of the given kinds (C circle, R ray, L label, P paragraph) as lines, keyed by page and locus.
    """
    out: dict[tuple[str, str], list[Word]] = {}
    for token in corpus.tokens():
        if token.kind not in kinds or token.page in without or (hands and token.hand not in hands) or (pictures and token.picture not in pictures):
            continue
        out.setdefault((token.page, token.locus), []).extend(corpus.words_of(token, layers))
    return {key: line for key, line in out.items() if line}


def apart(one: float, other: float) -> float:
    return abs((one - other + 180) % 360 - 180)


def quarter_of(angle: float) -> int:
    """
    Which copy of the row (0 to 3) an angle lies over, by the cuts of the row.
    """
    return max(range(4), key=lambda q: -((angle - ROW_CUTS[q]) % 360))
