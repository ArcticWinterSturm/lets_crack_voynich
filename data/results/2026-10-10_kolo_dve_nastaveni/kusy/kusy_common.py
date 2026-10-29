"""
Shared code of cracker 'kusy' (pieces of words on discs): glyphs, the cuts of a word, the blocks of leaf f66r.

Cuts     four pieces: start / gallows / bench-and-e group / ending
         three pieces: front piece + number of e + back piece
         The core of a word are its glyphs e, ch, sh, k, t, p, f, ckh, cth, cph, cfh. The back piece (= ending) is
         all that stands after the last core glyph; the number of e is the run of e that closes the core; the front
         piece is the core without that run (it holds the start). A word without a core glyph is start + back piece.
Merged   when merged=True the variants that carry nothing are folded: t>k, f>p, sh>ch, cth>ckh, cfh>cph, a run of
         i to one i. Stated in every run.
Blocks   lines f66r.50 to f66r.62 from the transcript of RemoteFox with his columns (a cell that holds the same
         number of words in both lines is split into columns, any other cell is one unit, its words joined);
         the other blocks from the project reading, words paired from the left.
"""

from __future__ import annotations

import re
import json
from pathlib import Path
from functools import lru_cache
from dataclasses import dataclass

HERE = Path(__file__).parent
PACK = json.loads((HERE.parent / "pack.json").read_text())

GLYPH = re.compile(r"169v|169|170|171|172|195|r\?|c[ktpf]h|ch|sh|i+|.")
STARTS = (("q", "o"), ("o",), ("d",), ("y",), ("s",))
GALLOWS = {"k": "k", "t": "t", "p": "p", "f": "f", "ckh": "k", "cth": "t", "cph": "p", "cfh": "f"}
BENCHES = ("ch", "sh")
CORE = set(GALLOWS) | set(BENCHES) | {"e"}
BARE = {"y", "dy", "aiin", "ain", "air", "aiir", "ar", "al", "ol", "or", "am", "s", "l", "r", "o", "d", "m", "n"}
FOLD = {"t": "k", "f": "p", "sh": "ch", "cth": "ckh", "cfh": "cph", "cph": "cph"}
DESIGN = ("rary", "qor")
EMPTY = "-"

Word = tuple[str, ...]


@dataclass(frozen=True)
class Cut:
    word: str
    start: str
    gallows: str
    group: str
    ending: str
    front: str
    e: int
    back: str

    @property
    def residue(self) -> str:
        """
        What is left of the word when start and gallows are set aside.
        """
        return (self.group + self.ending).replace(EMPTY, "") or EMPTY

    @property
    def front0(self) -> str:
        """
        The front piece without the start.
        """
        if self.start != EMPTY and self.front.startswith(self.start):
            return self.front[len(self.start) :] or EMPTY
        return self.front

    @property
    def body(self) -> str:
        """
        The word without its start.
        """
        if self.start != EMPTY and self.word.startswith(self.start):
            return self.word[len(self.start) :] or EMPTY
        return self.word

    @property
    def tail(self) -> str:
        return "e" * self.e + (self.back if self.back != EMPTY else "") or EMPTY

    @property
    def last(self) -> str:
        return glyphs(self.word)[-1]

    @property
    def first(self) -> str:
        return glyphs(self.word)[0]

    @property
    def bench(self) -> str:
        return "c" if any(g in BENCHES or len(g) == 3 and g[0] == "c" for g in glyphs(self.word)) else EMPTY

    @property
    def etotal(self) -> int:
        return sum(g == "e" for g in glyphs(self.word))


@dataclass(frozen=True)
class Line:
    sign: str
    locus: str
    cells: tuple[str, ...]


@dataclass(frozen=True)
class Block:
    word: str
    source: str
    lines: tuple[Line, ...]

    @property
    def design(self) -> bool:
        return self.source == "transcript" and self.word in DESIGN


def glyphs(word: str) -> Word:
    return tuple(GLYPH.findall(word))


def folded(word: str) -> str:
    """
    The word with the variants that carry nothing folded together.
    """
    return "".join("i" if g[0] == "i" else FOLD.get(g, g) for g in glyphs(word))


@lru_cache(maxsize=None)
def cut(word: str, merged: bool = True) -> Cut:
    if merged:
        word = folded(word)
    g = glyphs(word)
    start: Word = ()
    if word not in BARE and len(g) > 1:
        start = next((s for s in STARTS if g[: len(s)] == s and len(g) > len(s)), ())
    rest = g[len(start) :]
    at_core = [i for i, x in enumerate(g) if x in CORE]
    if not at_core:
        front, count, back = start, 0, rest
    else:
        core, back = g[: at_core[-1] + 1], g[at_core[-1] + 1 :]
        count = 0
        while count < len(core) and core[-1 - count] == "e":
            count += 1
        front = core[: len(core) - count]
    tall = next((i for i, x in enumerate(rest) if x in GALLOWS), None)
    gallows = GALLOWS[rest[tall]] if tall is not None else EMPTY
    middle = rest[: len(rest) - len(back)] if len(back) <= len(rest) else ()
    group = []
    for i, x in enumerate(middle):
        if i == tall:
            if len(x) == 3:
                group.append("ch")
            continue
        group.append(x)
    told = lambda piece: "".join(piece) or EMPTY
    return Cut(word, told(start), gallows, told(group), told(back), told(front), count, told(back))


def unit(word: str, name: str, merged: bool = True):
    """
    One piece of the word by name; None for a missing word.
    """
    if word is None:
        return None
    return getattr(cut(word, merged), name)


def plain(text: str) -> str:
    text = re.sub(r"\{((?:\([a-z]+\)|[^/{}()])+)/(?:\([a-z]+\)|[^{}()])*[})]", r"\1", text)
    return text.replace("(", "").replace(")", "").replace("|", "")


def transcript_blocks() -> list[Block]:
    """
    Lines f66r.50 to f66r.62 as RemoteFox wrote them down; the decorative first sign he marks |p| is taken off.
    """
    loci = iter(range(50, 63))
    blocks = []
    for block in PACK["leaf_remotefox"]:
        lines = []
        for line in block["lines"]:
            cells = []
            for at, column in enumerate(line["columns"]):
                words = list(column)
                if at == 0 and line["as_written"][0].startswith("|"):
                    words[0] = plain(re.sub(r"^\|[^|]*\|", "", line["as_written"][0]).split()[0])
                cells.append(tuple(words))
            lines.append((line["sign"], f"f66r.{next(loci)}", cells))
        blocks.append(Block(block["column_word"], "transcript", split_cells(lines)))
    return blocks


def split_cells(lines: list[tuple[str, str, list[tuple[str, ...]]]]) -> tuple[Line, ...]:
    """
    A column whose cells hold the same number of words in every line that has the column becomes that many
    columns; any other cell is one unit with its words joined.
    """
    width = max(len(cells) for _, _, cells in lines)
    made: list[list[str]] = [[] for _ in lines]
    for at in range(width):
        present = [cells[at] for _, _, cells in lines if at < len(cells)]
        even = len({len(cell) for cell in present}) == 1
        for row, (_, _, cells) in enumerate(lines):
            if at >= len(cells):
                continue
            made[row] += list(cells[at]) if even else ["".join(cells[at])]
    return tuple(Line(sign, locus, tuple(cells)) for (sign, locus, _), cells in zip(lines, made))


def project_blocks(all_blocks: bool = False) -> list[Block]:
    """
    The blocks of the project reading that the transcript does not hold (lines f66r.64 and on); with all_blocks
    every block of the project reading. Lines without text are left out.
    """
    in_transcript = {block["column_word"] for block in PACK["leaf_remotefox"]}
    blocks = []
    for block in PACK["leaf_project"]:
        if block["column_word"] in in_transcript and not all_blocks:
            continue
        lines = tuple(Line(line["sign"], line["locus"], tuple(line["words"])) for line in block["lines"] if line["words"])
        blocks.append(Block(block["column_word"], "project", lines))
    return blocks


def line_pairs(block: Block) -> list[tuple[Line, Line]]:
    return [(block.lines[a], block.lines[b]) for a in range(len(block.lines)) for b in range(a + 1, len(block.lines))]


def columns(first: Line, second: Line) -> list[tuple[str, str]]:
    """
    The cells of two lines paired from the left.
    """
    return list(zip(first.cells, second.cells))


def all_lines() -> list[Line]:
    """
    Every text line of the leaf once: the transcript for f66r.50 to f66r.62, the project reading for the rest.
    """
    lines = [line for block in transcript_blocks() for line in block.lines]
    have = {line.locus for line in lines}
    for block in PACK["leaf_project"]:
        for line in block["lines"]:
            if line["words"] and line["locus"] not in have:
                lines.append(Line(line["sign"], line["locus"], tuple(line["words"])))
    return lines
