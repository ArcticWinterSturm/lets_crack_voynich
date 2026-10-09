"""
Shared pieces of the opponent of the direction "list" (the leaf f66r as a worked example of the wheel).

The wheel of f57v as the project reads it, the leaves f66r and f49v read straight from the transcript, and
the sign that stands before each line. The signs of f66r are put to the lines the way the block of the
transcript on the page remotefox_analyza_kola.md puts them: 34 signs, 32 lines, two signs without a line
(an o above line 18 and a t above line 24). Nothing of the seeker's folder is imported.

Run from data/:
PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <script>
"""
from __future__ import annotations
import f57v_reading as reading
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual
from lines import GLYPHS
from pathlib import Path
from q_marker import read_lines
from dataclasses import dataclass

TRANSCRIPT = Path("ZL3b-n.txt")
ROW = "prstenec2"
OUTER = "prstenec1"
THIRD = "prstenec3"
INNER = "prstenec4"
PLACES = 17
REACH = 3.0

F66R_SIGNS = (
    "y o s sh y d o",
    "f 169 x air d sh",
    "y f f y",
    "d s f",
    "c 172 x o 195 l r t o x p d",
)
F66R_LONE = {18: "o", 24: "t"}
F66R_COLUMN = {
    "rary": (1, 2),
    "sals": (3, 4),
    "qor": (5, 6, 7),
    "dary": (8, 9),
    "ykeol": (10, 11, 12),
    "saly": (13,),
    "salf": (15, 16),
    "fary": (17,),
    "qotesy": (18, 19, 20),
    "ykaly": (21, 22),
    "doly": (23,),
    "saiin": (24, 25, 26),
    "qokal": (27, 28),
    "qolsa": (29, 30, 31),
    "raral": (32,),
}
F66R_BESIDE = {
    "rary": "y o",
    "sals": "s sh",
    "qor": "y d o",
    "dary": "f 169",
    "ykeol": "x air d",
    "saly": "sh y",
    "salf": "f f",
    "fary": "y o",
    "qotesy": "d s f",
    "ykaly": "c 172",
    "doly": "x t",
    "saiin": "o 172 l",
    "qokal": "r t",
    "qolsa": "o x p",
    "raral": "d",
}
F49V_SIGNS = "f o r y e ɔ k s p o 2 y e ɔ 164 p o 2 y e ɔ d y e k y".split()
F49V_PARAGRAPHS = ((1, 13), (14, 17), (18, 26))
GALLOWS = ("k", "t", "p", "f")
BENCHED = ("ckh", "cth", "cph", "cfh")


@dataclass(frozen=True)
class LeafLine:
    number: int
    sign: str
    paragraph: int
    place: int
    words: tuple[str, ...]

    @property
    def pieces(self) -> list[str]:
        return [piece for word in self.words for piece in word.split(",")]


def build_wheel() -> virtual.Wheel:
    return virtual.Wheel(reading.joined(turntable.ring_items()))


def glyphs(word: str) -> tuple[str, ...]:
    return tuple(GLYPHS.findall(word.replace(",", "")))


def f66r() -> list[LeafLine]:
    text = paragraph_lines("f66r")
    signs = [sign for group in F66R_SIGNS for sign in group.split()]
    if len(text) != len(signs):
        raise ValueError(f"f66r: {len(text)} lines, {len(signs)} signs")

    out, number = [], 0
    for paragraph, group in enumerate(F66R_SIGNS, 1):
        for place, sign in enumerate(group.split(), 1):
            out.append(LeafLine(number + 1, sign, paragraph, place, tuple(text[number])))
            number += 1

    return out


def f49v() -> list[LeafLine]:
    text = paragraph_lines("f49v")
    if len(text) != len(F49V_SIGNS):
        raise ValueError(f"f49v: {len(text)} lines, {len(F49V_SIGNS)} signs")

    out = []
    for number, (sign, words) in enumerate(zip(F49V_SIGNS, text), 1):
        paragraph = next(index for index, (first, last) in enumerate(F49V_PARAGRAPHS, 1) if first <= number <= last)
        out.append(LeafLine(number, sign, paragraph, number - F49V_PARAGRAPHS[paragraph - 1][0] + 1, tuple(words)))

    return out


def paragraph_lines(page: str) -> list[list[str]]:
    return [line.words for line in read_lines(TRANSCRIPT) if line.page == page and line.locus_type.startswith("P")]


def gallows_of(words: tuple[str, ...]) -> dict[str, int]:
    tally = {name: 0 for name in GALLOWS + BENCHED}
    for word in words:
        for glyph in glyphs(word):
            if glyph in tally:
                tally[glyph] += 1

    return tally


def k_and_t(words: tuple[str, ...]) -> tuple[int, int]:
    tally = gallows_of(words)
    return tally["k"] + tally["ckh"], tally["t"] + tally["cth"]
