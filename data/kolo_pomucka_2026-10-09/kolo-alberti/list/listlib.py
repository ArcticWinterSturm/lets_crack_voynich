"""
Shared pieces for the play with the leaf f66r against the wheel of f57v (direction "list").

The wheel as the project reads it, the row as 68 cells, what stands under a cell on the other rings, the
leaf f66r as lines with the sign before each line and the word of the left column, and cuts of the scans.
Nothing is measured here.

Imported by the scripts of this folder; they run from data/ with
PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <script>
"""
from __future__ import annotations
import math
import f57v_reading as reading
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual
from PIL import Image
from pathlib import Path
from lines import GLYPHS
from dataclasses import dataclass
from q_marker import read_lines

HERE = Path(__file__).parent
ROW, OUTER, THIRD, INNER = "prstenec2", "prstenec1", "prstenec3", "prstenec4"
RINGS = {"1": OUTER, "2": ROW, "3": THIRD, "4": INNER}
PLACES = 17
REACH = 3.0
WHEEL_SCAN = Path("scans/f57v.jpg")
LEAF_SCAN = Path("scans/f66r.jpg")
CENTRE = turntable.CENTRE
CUTS = turntable.CUTS

# the sign before every line of f66r (34 signs, 32 lines; two signs stand without a line) and the word of
# the left column that stands at the height of the line; 195 is read as 172 (the same fork, paler)
SIGNS = "y o s sh y d o | f 169 x air d sh | y f f y | d s f | c 172 x o 172 l r t o x p d".replace("|", "").split()
LONE = {17: "o", 23: "t"}
COLUMN = {1: "rary", 3: "sals", 5: "qor", 8: "dary", 10: "ykeol", 13: "saly", 15: "salf", 17: "fary", 18: "qotesy",
          21: "ykaly", 23: "doly", 24: "saiin", 27: "qokal", 29: "qolsa", 32: "raral"}
BESIDE = {"rary": "y o", "sals": "s sh", "qor": "y d o", "dary": "f 169", "ykeol": "x air d", "saly": "sh y",
          "salf": "f f", "fary": "y o", "qotesy": "d s f", "ykaly": "c 172", "doly": "x t", "saiin": "o 172 l",
          "qokal": "r t", "qolsa": "o x p", "raral": "d"}
PARAGRAPHS = ((1, 7), (8, 13), (14, 17), (18, 20), (21, 32))


@dataclass(frozen=True)
class Cell:
    quarter: int
    place: int
    text: str
    middle: float


@dataclass(frozen=True)
class LeafLine:
    number: int
    sign: str
    column: str
    words: tuple[str, ...]
    first_of_paragraph: bool


def build() -> virtual.Wheel:
    return virtual.Wheel(reading.joined(turntable.ring_items()))


def cells(wheel: virtual.Wheel) -> list[Cell]:
    row = wheel.standing(ROW)
    return [Cell(index // PLACES + 1, index % PLACES + 1, item.shown, item.middle) for index, item in enumerate(row)]


def under(wheel: virtual.Wheel, angle: float, ring: str, reach: float = REACH) -> list:
    return [item for item in wheel.standing(ring) if item.covers(angle) or virtual.apart(item.middle, angle) <= reach]


def glyphs(word: str) -> tuple[str, ...]:
    return tuple(GLYPHS.findall(word.replace(",", "")))


def leaf() -> list[LeafLine]:
    text = [line for line in read_lines(Path("ZL3b-n.txt")) if line.page == "f66r" and line.locus_type.startswith("P")]
    starts = {first for first, _ in PARAGRAPHS}
    out, column = [], ""
    for number, (sign, line) in enumerate(zip(SIGNS, text), 1):
        column = COLUMN.get(number, column)
        out.append(LeafLine(number, sign, column, tuple(line.words), number in starts))
    return out


def upright(scan: Path, centre: tuple[int, int], angle: float, inner: float, outer: float, half: float, scale: float = 2.0) -> Image.Image:
    """
    The piece of a round drawing between two radii and `half` degrees to each side of `angle`, turned so
    that the ray of `angle` points up.
    """
    image = Image.open(scan)
    reach = int(outer + 20)
    box = (centre[0] - reach, centre[1] - reach, centre[0] + reach, centre[1] + reach)
    square = image.crop(box).rotate(angle, resample=Image.BICUBIC, center=(reach, reach), fillcolor=(255, 255, 255))
    width = int(outer * math.sin(math.radians(half))) + 6
    cut = square.crop((reach - width, reach - int(outer), reach + width, reach - int(inner)))
    return cut.resize((int(cut.width * scale), int(cut.height * scale)), Image.LANCZOS)


def wheel_cut(angle: float, ring: str, half: float = 3.0, scale: float = 3.0) -> Image.Image:
    inner, outer = CUTS[ring]
    return upright(WHEEL_SCAN, CENTRE, angle, inner, outer, half, scale)


def strip(pictures: list[Image.Image], gap: int = 12) -> Image.Image:
    height = max(picture.height for picture in pictures)
    width = sum(picture.width for picture in pictures) + gap * (len(pictures) - 1)
    out = Image.new("RGB", (width, height), (255, 255, 255))
    at = 0
    for picture in pictures:
        out.paste(picture.convert("RGB"), (at, 0))
        at += picture.width + gap
    return out
