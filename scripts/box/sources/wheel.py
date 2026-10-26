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
"""

from __future__ import annotations

import csv
import f57v_drawing
import f57v_reading
from typing import Literal
from canon_alphabet import GLYPHS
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


def device(reading: WheelReading = "remotefox"):
    """The wheel the programs of wheel_programs.py run on (wheel_programs.Wheel), over rings(reading)."""
    import wheel_programs

    return wheel_programs.Wheel({ring: [(item.text, item.start, item.end) for item in found] for ring, found in rings(reading).items()})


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
class Geometry:
    click: float
    row_places: int
    quarters: tuple[float, ...]
    items: dict[int, int]
    source: Source
