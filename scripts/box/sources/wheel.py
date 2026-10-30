"""
The wheel of f57v: its four rings item by item with their arcs, the row of seventeen, the geometry and the centre,
and the device the wheel programs run on.

Reading   "remotefox" (the default): data/f57v_prstence.tsv with his reading laid over it by f57v_reading.joined
          (saly, dydas, saiin one word each, I and c of the row read e, g of ring 1 read m ...; f57v_reading.py
          stays as it is, only RemoteFox changes it). "transliteration": the table as it is.
Items     kind "sign" a numbered sign (@169;v ...), "mark" a single glyph or an item of two glyphs read as marks
          (f57v_reading.RED), "word" the rest; doubted is his doubt (f57v_reading.DOUBTED: the reading r kept for
          now); units are the item in the alphabet of the wheel.
Geometry  a click is a place of the row (360 / 68 degrees); the row is seventeen places four times round
          ring 2, the quarters start at its places 1, 18, 35, 52.
Centre    the words inside ring 4 as the drawings of the wheel have them (f57v_drawing.ALONG and RAYS: otodaram,
          not ZL's otodara[g:m]), with his readings of f57v_reading.CENTRE (ara?arar -> aralarar).
Glyphs    glyphs(ring): every item with the angle of every glyph (an EVA letter or a numbered sign) and of every unit
          of the canon over them, measured on the scan by scripts/f57v_glyph_angles.py (paths.GLYPH_ANGLES, in the
          code bundle; the method and its precision in its docstring). Rings 1 to 4 as rings() has them, ring 0 the inscriptions
          of the centre (four along an arc, four along a ray), ring 5 the word dairal outside ring 1.
"""

from __future__ import annotations

import re
import csv
import functools
import f57v_drawing
import f57v_reading
from typing import Literal
from canon_alphabet import UNIT
from canon_alphabet import GLYPHS
from canon_alphabet import GALLOWS
from dataclasses import dataclass

from box.sources import paths
from box.sources.alphabet import CANON
from box.sources.alphabet import Units
from box.sources.alphabet import Alphabet
from box.sources.provenance import Source
from box.sources.provenance import file_source
from box.sources.provenance import text_source

RINGS = (1, 2, 3, 4)
ROW_RING = 2
ROW_PLACES = 17
ROW_ITEMS = 68
CLICK = 360 / ROW_ITEMS
CENTRE_RING = 0
OUTSIDE_RING = 5
RING_LABELS = {1: "1", 2: "2", 3: "3", 4: "4", CENTRE_RING: "centre", OUTSIDE_RING: "outside"}
SCAN_CENTRE = (1728, 1459)
INK_BANDS = {1: (1080, 1176), 2: (880, 964), 3: (690, 778), 4: (526, 594)}
PIECE = re.compile(r"@\d+;|[^'\s]")

WheelReading = Literal["remotefox", "transliteration"]


def rings(reading: WheelReading = "remotefox", alphabet: Alphabet = CANON) -> dict[int, list[Item]]:
    """
    The items of rings 1 (outermost) to 4 in their order on the ring.

    Raises:
        ValueError: An unknown reading.
    """
    if reading not in ("remotefox", "transliteration"):
        raise ValueError(f"unknown reading {reading!r}: remotefox or transliteration")

    with paths.RINGS.open(encoding="utf-8") as table:
        rows = list(csv.DictReader(table, delimiter="\t"))
    raw = {f"prstenec{ring}": [(row["text"], float(row["uhel_zacatku"]), float(row["uhel_konce"])) for row in rows if row["prstenec"] == str(ring)] for ring in RINGS}
    found = f57v_reading.joined(raw) if reading == "remotefox" else raw
    note = "read by f57v_reading.joined" if reading == "remotefox" else "as transliterated"
    source = file_source(paths.RINGS, reading, note)
    return {ring: [item_of(ring, place, entry, source, alphabet) for place, entry in enumerate(found[f"prstenec{ring}"])] for ring in RINGS}


def item_of(ring: int, place: int, entry: tuple[str, float, float], source: Source, alphabet: Alphabet) -> Item:
    name = f"prstenec{ring}"
    text, start, end = entry
    if "@" in text:
        kind = "sign"
    elif (name, text) in f57v_reading.RED or len(GLYPHS.findall(text.replace("'", ""))) == 1:
        kind = "mark"
    else:
        kind = "word"
    return Item(ring, place, text, start, end, kind, f57v_reading.doubted(name, entry), (name, text) in f57v_reading.RED, alphabet.units(text.replace("'", "")), source)


def items(ring: int, reading: WheelReading = "remotefox", alphabet: Alphabet = CANON) -> list[Item]:
    return rings(reading, alphabet)[ring]


def row(reading: WheelReading = "remotefox", alphabet: Alphabet = CANON) -> list[Item]:
    """
    The row of seventeen, four times round ring 2 (68 items).

    Raises:
        ValueError: When ring 2 is not 68 items long.
    """
    found = items(ROW_RING, reading, alphabet)
    if len(found) != ROW_ITEMS:
        raise ValueError(f"ring {ROW_RING} has {len(found)} items, the row is {ROW_ITEMS}")
    return found


def geometry(reading: WheelReading = "remotefox") -> Geometry:
    found = row(reading)
    quarters = tuple(found[k * ROW_PLACES].start for k in range(ROW_ITEMS // ROW_PLACES))
    return Geometry(CLICK, ROW_PLACES, quarters, {ring: len(ring_items) for ring, ring_items in rings(reading).items()}, found[0].source)


def centre(alphabet: Alphabet = CANON) -> list[Item]:
    """
    The words of the centre, ring 0, as the drawings of the wheel have them (f57v_drawing: four along the rings,
    four on the rays), read as RemoteFox reads them (f57v_reading.CENTRE); start is the angle of the word.
    """
    source = text_source("scripts/f57v_drawing.py", repr((f57v_drawing.ALONG, f57v_drawing.RAYS)), "remotefox", "ALONG and RAYS read by f57v_reading.CENTRE")
    out = []
    for written, angle, *_ in f57v_drawing.ALONG + f57v_drawing.RAYS:
        for text in f57v_reading.CENTRE.get(written, written).split():
            out.append(Item(0, len(out), text, float(angle), float(angle), "word", False, False, alphabet.units(text), source))
    return out


def glyphs(ring: int, alphabet: Alphabet = CANON) -> list[GlyphItem]:
    """
    The items of a ring (1 to 4, 0 the centre, 5 dairal outside ring 1) with the angle of every glyph and unit.

    Raises:
        ValueError: An unknown ring, or a table of glyph angles measured over other items than rings() gives today.
    """
    found = glyph_rings(alphabet)
    if ring not in found:
        raise ValueError(f"unknown ring {ring}: one of {sorted(found)}")
    return found[ring]


def glyph_rings(alphabet: Alphabet = CANON) -> dict[int, list[GlyphItem]]:
    """Every ring of glyphs(), the outer disc first: 5 (dairal), 1, 2, 3, 4, 0 (the centre)."""
    rows = glyph_rows(paths.GLYPH_ANGLES.stat().st_mtime_ns)
    source = file_source(paths.GLYPH_ANGLES, "remotefox", "measured on the scan by f57v_glyph_angles.py")
    by_item: dict[tuple[int, int], list[dict[str, str]]] = {}
    for row in rows:
        by_item.setdefault((ring_number(row["ring"]), int(row["place"])), []).append(row)

    out: dict[int, list[GlyphItem]] = {ring: [] for ring in (OUTSIDE_RING, *RINGS, CENTRE_RING)}
    for (ring, place), found in by_item.items():
        out[ring].append(glyph_item(ring, place, found, source, alphabet))
    for ring in out:
        out[ring].sort(key=lambda item: item.place)
    check_against_rings(out)
    return out


@functools.cache
def glyph_rows(mtime_ns: int) -> tuple[dict[str, str], ...]:
    with paths.GLYPH_ANGLES.open(encoding="utf-8") as table:
        return tuple(csv.DictReader((line for line in table if not line.startswith("#")), delimiter="\t"))


def ring_number(label: str) -> int:
    return next(ring for ring, name in RING_LABELS.items() if name == label)


def glyph_item(ring: int, place: int, rows: list[dict[str, str]], source: Source, alphabet: Alphabet) -> GlyphItem:
    rows = sorted(rows, key=lambda row: int(row["index"]))
    text = rows[0]["item"]
    found = tuple(Glyph(row["glyph"], float(row["start"]), float(row["end"]), float(row["inner"]), float(row["outer"]), row["quality"], float(row["precision"])) for row in rows)
    if tuple(glyph.text for glyph in found) != pieces(text):
        raise ValueError(f"ring {ring} place {place}: glyphs {[glyph.text for glyph in found]} do not spell {text!r}")

    layout = rows[0]["layout"]
    spans = unit_spans(text)
    readings = alphabet.units(text.replace("'", "").replace(" ", ""))
    units = []
    for index, ((first, last), unit_readings) in enumerate(zip(spans, readings, strict=True)):
        covered = found[first:last]
        if layout == "ray":
            start, end = min(glyph.start for glyph in covered), max(glyph.end for glyph in covered)
        else:
            start, end = covered[0].start, covered[-1].end
        units.append(Unit(index, "".join(glyph.text for glyph in covered), unit_readings, (first, last), start, end))
    kind = "sign" if "@" in text else "mark" if len(found) == 1 or (f"prstenec{ring}", text) in f57v_reading.RED else "word"
    return GlyphItem(ring, place, text, kind, layout, found, tuple(units), source)


def check_against_rings(found: dict[int, list[GlyphItem]]) -> None:
    for ring, items_of_ring in rings().items():
        measured = [(item.text, item.start, item.end) for item in found[ring]]
        today = [(item.text, item.start, item.end) for item in items_of_ring]
        if measured != today:
            raise ValueError(f"{paths.relative(paths.GLYPH_ANGLES)} was measured over other items of ring {ring} than rings() gives; rerun scripts/f57v_glyph_angles.py")


def pieces(text: str) -> tuple[str, ...]:
    """The glyphs of an item as they stand on the parchment: every EVA letter, a numbered sign (@170;) one glyph."""
    return tuple(PIECE.findall(text))


def unit_spans(text: str) -> tuple[tuple[int, int], ...]:
    """
    The glyphs every unit of the canon covers, (first, last + 1) into pieces(text): ch two glyphs, aiin four, ckh
    three, a bare c before a gallows two (as canon_alphabet.unit_readings cuts them). Words split by a space
    (ocfhor okear) are cut word by word.

    Raises:
        ValueError: When the cut does not give as many units as canon_alphabet.unit_readings.
    """
    out: list[tuple[int, int]] = []
    offset = 0
    for word in text.replace("'", "").split():
        cut = [(match.start(), match.end(), match.group()) for match in UNIT.finditer(word)]
        starts = [match.start() for match in PIECE.finditer(word)]
        index = 0
        while index < len(cut):
            start, end, unit = cut[index]
            if unit == "c" and index + 1 < len(cut) and cut[index + 1][2] in GALLOWS:
                end = cut[index + 1][1]
                index += 1
            out.append((offset + starts.index(start), offset + sum(1 for at in starts if at < end)))
            index += 1
        offset += len(starts)

    expected = sum(len(CANON.units(word)) for word in text.replace("'", "").split())
    if len(out) != expected:
        raise ValueError(f"{text!r}: {len(out)} unit spans, the canon cuts {expected} units")
    return tuple(out)


def device(reading: WheelReading = "remotefox"):
    """The wheel the programs of wheel_programs.py run on (wheel_programs.Wheel), over rings(reading)."""
    from box.wheel import programs

    return programs.Wheel({ring: [(item.text, item.start, item.end) for item in found] for ring, found in rings(reading).items()})


@dataclass(frozen=True, slots=True)
class Item:
    """An item of a ring: the ring (0 the centre), its place on the ring from 0, its text, its arc in degrees."""

    ring: int
    place: int
    text: str
    start: float
    end: float
    kind: str
    doubted: bool
    red: bool
    units: Units
    source: Source

    @property
    def middle(self) -> float:
        return (self.start + (self.end - self.start) % 360 / 2) % 360


@dataclass(frozen=True, slots=True)
class Glyph:
    """
    One glyph on the parchment: an EVA letter or a numbered sign, its arc in degrees (clockwise from the top), its
    radii in points of the scan, how its edges were found (edge of the item, gap, joined, prior) and the precision
    of the cut after it in degrees (the half width of the valley of ink it lies in).
    """

    text: str
    start: float
    end: float
    inner: float
    outer: float
    quality: str
    precision: float

    @property
    def middle(self) -> float:
        return (self.start + (self.end - self.start) % 360 / 2) % 360


@dataclass(frozen=True, slots=True)
class Unit:
    """One unit of the canon in an item: its index, its EVA, its readings, the glyphs it covers and its arc."""

    index: int
    eva: str
    readings: tuple[tuple[str, ...], ...]
    glyphs: tuple[int, int]
    start: float
    end: float


@dataclass(frozen=True, slots=True)
class GlyphItem:
    """
    An item with its glyphs and units. layout: "ring" (written along a ring, clockwise), "along" (an inscription of
    the centre along an arc, clockwise), "ray" (an inscription of the centre along a ray, from the centre out: its
    glyphs follow one another in radius, not in angle).
    """

    ring: int
    place: int
    text: str
    kind: str
    layout: str
    glyphs: tuple[Glyph, ...]
    units: tuple[Unit, ...]
    source: Source

    @property
    def start(self) -> float:
        return min(glyph.start for glyph in self.glyphs) if self.layout == "ray" else self.glyphs[0].start

    @property
    def end(self) -> float:
        return max(glyph.end for glyph in self.glyphs) if self.layout == "ray" else self.glyphs[-1].end


@dataclass(frozen=True, slots=True)
class Geometry:
    click: float
    row_places: int
    quarters: tuple[float, ...]
    items: dict[int, int]
    source: Source
