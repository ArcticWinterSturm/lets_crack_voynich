"""
Shared pieces for the lens 'priklady': the seam table of I90 (bucket form, t as k, f as p, sh as ch), the
rings of f57v as the project reads them, and the cut of a word into start and rest.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <script>
"""

from __future__ import annotations

import corpus
import metrics
import word_parts
from collections import Counter

RING1 = "[v] saly soeos [vs ar] okees [o d] soefchees [l m] sos okey defo [f o] rkedam [sh] ofol sar ddal yty [s y] daiir otey dshdy dkals oty pchchy [a r] opaiin dal karody [v r] okeey daram qokar okal okal [d o l] shkeal dydas [o k] sher saiin"
RING3 = "daiin otey ofchey shes [o d] okeeod [l o] lkeeol dkedar [yf] aros [s y] chedaiin [k] eeety [x] deeodal [vo] tchor [sh] kedar dal [172] daiin aiin otal daro [v]"
RING4 = "[o] [v] [l] [r] [m] aiin [d] [170] [c] [f] [s] [y] [l] [k] [x] [l] [r] [171] [ar] [o] [r?] [y] [t] [l] [s] [d] [y] dar teodar otodal sheky oteeody [x] [s] [l]"
ROW = "o l d r v x k m f 169 t r? 170 171 y c 172".split()
CENTRE = "otodaram oparairdly otardaly aralarar okeely ocfhor okear arkaldy olkeedal".split()
COLUMN_WORDS = "rary sals qor dary ykeol saly salf fary qotesy ykaly doly saiin qokal qolsa raral".split()
COLUMN_SIGNS = "y o s sh y d o f 169 x air d sh y f f y o d s f c 172 x t o 195 l r t o x p d".split()
FLOOR = 5


def glyphs(text: str, merged: bool = True) -> tuple[str, ...]:
    if any(char.isdigit() for char in text) or "?" in text:
        return (text,)
    return corpus.glyphs_of(text, merged)


def shape(word: tuple[str, ...]) -> tuple[str, str]:
    start, core, ending = word_parts.split(word)
    rest = core + ending
    return "".join(start) or "nic", rest[0] if rest else "-"


def cut(text: str, merged: bool = False) -> tuple[str, str]:
    """
    Start and rest of a word as written (free variants kept unless merged).
    """
    word = glyphs(text, merged)
    start, core, ending = word_parts.split(word)
    return "".join(start), "".join(core + ending)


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


def told(starts: dict, end: str, word: str) -> tuple[str, str, int, str, bool | None]:
    """
    For a word after an end: its start, the first glyph of its rest, the pairs the text has in that place,
    the three commonest starts of the text there, and whether the written start is the commonest (None when
    the text has fewer than FLOOR pairs).
    """
    start, first = shape(glyphs(word))
    found = starts.get((end, first), Counter())
    total = sum(found.values())
    top = ", ".join(f"{name} {times / total:.0%}" for name, times in found.most_common(3)) if total else "-"
    if total < FLOOR:
        return start, first, total, top, None
    best = found.most_common(1)[0][1]
    return start, first, total, top, found[start] == best


def items(written: str) -> list[tuple[str, bool]]:
    """
    Items of a ring in order, each with whether it is a mark.
    """
    found, inside = [], False
    for token in written.replace("[", " [ ").replace("]", " ] ").split():
        if token in "[]":
            inside = token == "["
            continue
        found.append((token, inside))
    return found


def entries(written: str) -> list[tuple[tuple[str, ...], list[str]]]:
    """
    A ring as entries: a group of marks (empty for words before the first group) and the words up to the
    next group.
    """
    found: list[tuple[tuple[str, ...], list[str]]] = [((), [])]
    inside = False
    for token in written.replace("[", " [ ").replace("]", " ] ").split():
        if token == "[":
            inside = True
            found.append(((), []))
        elif token == "]":
            inside = False
        elif inside:
            found[-1] = (found[-1][0] + (token,), found[-1][1])
        else:
            found[-1][1].append(token)
    return [entry for entry in found if entry[0] or entry[1]]
