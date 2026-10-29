"""
Shared pieces for the check of the proposal 'the four words before the table' (lens priklady, second checker).

Text      data/corpus/tokens.tsv, column 'written' (raw EVA, the same rows the first run's opening.py read, so
          734 paragraph openings and 513 first lines of nine words or more are the same sets).
Cut       start / rest by word_parts.split on the glyphs of lines.GLYPHS (start is qo, o, q, d, y, s or nothing).
Letter    the paragraph letter: a tall sign before d, ch or sh at the head of the first word of a line (the
          reader's rule, header.py strip_letter).
Spelling  four levels, each adds to the one before:
          L0  the rest as written
          L1  the three rules the proposal's table names: a run of e as one e, final dy as y, f as p
          L2  what the reader's script did (header.py bare): t as k, f as p, sh as ch, cth as ckh, cfh as cph,
              strokes ii as i, a run of e as one e, final edy as ey
          L3  L2 and the aiin family (ain, air, ar after ii as i) as one sign N at the end of the rest
Seam      the table of I90: bucket form, free forms merged, hands 123; (last glyph of the word before, first
          glyph of the rest) -> Counter of starts.
Likeness  1 - edit distance over the longer one, on glyphs (the first run's measure, opening.py likeness).

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <script>
"""

from __future__ import annotations

import re
import csv
import corpus
import metrics
import word_parts
from lines import GLYPHS
from collections import Counter
from collections import defaultdict

RING1 = "[v] saly soeos [vs ar] okees [o d] soefchees [l m] sos okey defo [f o] rkedam [sh] ofol sar ddal yty [s y] daiir otey dshdy dkals oty pchchy [a r] opaiin dal karody [v r] okeey daram qokar okal okal [d o l] shkeal dydas [o k] sher saiin"
RING3 = "daiin otey ofchey shes [o d] okeeod [l o] lkeeol dkedar [yf] aros [s y] chedaiin [k] eeety [x] deeodal [vo] tchor [sh] kedar dal [172] daiin aiin otal daro [v]"
RING4 = "[o] [v] [l] [r] [m] aiin [d] [170] [c] [f] [s] [y] [l] [k] [x] [l] [r] [171] [ar] [o] [r?] [y] [t] [l] [s] [d] [y] dar teodar otodal sheky oteeody [x] [s] [l]"
MERGE = (("cth", "ckh"), ("cfh", "cph"), ("sh", "ch"), ("t", "k"), ("f", "p"))
LEVELS = ("L0", "L1", "L2", "L3")


def read() -> tuple[dict[str, list[str]], dict[str, dict]]:
    with open("corpus/tokens.tsv", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle, delimiter="\t", quoting=csv.QUOTE_NONE))
    lines = defaultdict(list)
    meta = {}
    for row in rows:
        locus = f"{row['page']}.{row['locus']}"
        lines[locus].append(row["written"])
        meta[locus] = {"kind": row["kind"], "opens": row["opens"] == "1", "hand": row["hand"], "language": row["language"], "page": row["page"]}
    return dict(lines), meta


def letter_off(words: list[str]) -> list[str]:
    if words and re.match(r"^[ptkf](d|ch|sh)", words[0]):
        return [words[0][1:]] + list(words[1:])
    return list(words)


def cut(word: str) -> tuple[str, str]:
    glyphs = tuple(GLYPHS.findall(word))
    start, core, ending = word_parts.split(glyphs)
    return "".join(start), "".join(core + ending)


def spell(rest: str, level: str) -> str:
    if level == "L0":
        return rest
    if level == "L1":
        rest = re.sub(r"e+", "e", rest)
        rest = re.sub(r"dy$", "y", rest)
        return rest.replace("cfh", "cph").replace("f", "p")
    for old, new in MERGE:
        rest = rest.replace(old, new)
    rest = re.sub(r"i+", "i", rest)
    rest = re.sub(r"e+", "e", rest)
    rest = re.sub(r"edy$", "ey", rest)
    if level == "L3":
        rest = re.sub(r"(ain|air|ar)$", "N", rest)
    return rest


def bare(word: str, level: str) -> str:
    return spell(cut(word)[1], level)


def rests(words: list[str], level: str, head: bool = True) -> list[str]:
    return [bare(word, level) for word in (letter_off(words) if head else words)]


def glyphs(text: str) -> tuple[str, ...]:
    return tuple(GLYPHS.findall(text))


def likeness(a: str, b: str) -> float:
    x, y = glyphs(a), glyphs(b)
    row = list(range(len(y) + 1))
    for i, gx in enumerate(x, 1):
        new = [i]
        for j, gy in enumerate(y, 1):
            new.append(min(row[j] + 1, new[j - 1] + 1, row[j - 1] + (gx != gy)))
        row = new
    return 1 - row[-1] / max(len(x), len(y), 1)


def items(written: str) -> list[tuple[str, bool]]:
    found, inside = [], False
    for token in written.replace("[", " [ ").replace("]", " ] ").split():
        if token in "[]":
            inside = token == "["
            continue
        found.append((token, inside))
    return found


def ring_words(written: str) -> list[str]:
    return [word for word, is_mark in items(written) if not is_mark]


def stretches(written: str) -> list[list[str]]:
    """
    Runs of neighbouring words of a ring with no mark between them.
    """
    found: list[list[str]] = [[]]
    for word, is_mark in items(written):
        if is_mark:
            if found[-1]:
                found.append([])
        else:
            found[-1].append(word)
    return [run for run in found if run]


def merged_glyphs(text: str) -> tuple[str, ...]:
    if any(char.isdigit() for char in text) or "?" in text:
        return (text,)
    return corpus.glyphs_of(text, True)


def shape(word: tuple[str, ...]) -> tuple[str, str]:
    start, core, ending = word_parts.split(word)
    rest = core + ending
    return "".join(start) or "nic", rest[0] if rest else "-"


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


def fits(starts: dict, before: str, word: str, floor: int = 5) -> bool | None:
    """
    Does the word carry the commonest start the text gives after the last glyph of 'before' and before the first
    glyph of its rest? None when the text has fewer than floor pairs in that place.
    """
    start, first = shape(merged_glyphs(word))
    found = starts.get((merged_glyphs(before)[-1], first), Counter())
    total = sum(found.values())
    if total < floor:
        return None
    return found[start] == found.most_common(1)[0][1]
