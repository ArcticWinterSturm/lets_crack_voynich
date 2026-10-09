"""
Shared pieces of the seam play on the wheel of f57v: the rings laid on the 68 places of the row, steps by
items and by places, and the seam of the text as the target table.

Places    The row (ring 2) has 68 places, 17 to a quarter. An item of another ring gets a place by
          interpolation between the middles of the two signs of the row it stands between, so that the
          unequal widths of the quarters do not matter: u in [0, 68), column = u mod 17 (1 to 17, 1 is o),
          quarter = u div 17.
Seam      f57v_seam_on_wheel.Seam: last glyph of a word and first glyph of the next one on a line of a
          paragraph, how many times more often than the counts of the two glyphs give.

Run from data/ with PYTHONPATH=../scripts:<this folder>.
"""
from __future__ import annotations
import metrics
import f57v_reading as reading
import f66r_wheel_match as match
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual
import f57v_seam_on_wheel as on_wheel
from dataclasses import dataclass

ROW = "prstenec2"
INNER = "prstenec4"
SIGNS = 17
PLACES = 68
ROW_SIGNS = ("o", "l", "d", "r", "v", "x", "k", "m", "f/p", "169", "t", "r?", "170", "171", "y", "c", "172")
UNWRITTEN = {"v", "x", "c", "169", "169v", "170", "171", "172", "g"}
ENDS = ("y", "n", "l", "r", "s", "o", "d", "m")


@dataclass(frozen=True)
class Laid:
    text: str
    shown: str
    ring: str
    at: int
    start: float
    middle: float
    end: float

    @property
    def column(self) -> float:
        return self.middle % SIGNS + 1

    @property
    def quarter(self) -> int:
        return int(self.middle // SIGNS) + 1

    @property
    def first(self) -> str:
        return match.glyphs(self.text)[0] if not self.text[0].isdigit() else self.text

    @property
    def last(self) -> str:
        return match.glyphs(self.text)[-1] if not self.text[0].isdigit() else self.text

    @property
    def written(self) -> bool:
        return self.text not in UNWRITTEN

    def spans(self, place: float, reach: float = 0.35) -> bool:
        width = (self.end - self.start) % PLACES
        return (place - self.start + reach) % PLACES <= width + 2 * reach

    def said(self) -> str:
        return f"{self.shown}@Q{self.quarter}.{self.column:.1f}"


def wheel() -> virtual.Wheel:
    return virtual.Wheel(reading.joined(turntable.ring_items()))


def place_of(row: list[virtual.Standing], angle: float) -> float:
    """
    The place of an angle on the row, interpolated between the middles of the two signs it lies between.
    """
    for at in range(len(row)):
        here, there = row[at].middle, row[(at + 1) % len(row)].middle
        gap = (there - here) % 360
        into = (angle - here) % 360
        if into < gap:
            return (at + into / gap) % PLACES
    raise ValueError(angle)


def laid(made: virtual.Wheel, name: str) -> list[Laid]:
    row = made.standing(ROW)
    out = []
    for at, item in enumerate(made.standing(name)):
        out.append(Laid(item.text, item.shown, name, at, place_of(row, item.start), place_of(row, item.middle), place_of(row, item.end)))
    return out


def under(ring: list[Laid], place: float, reach: float = 0.35) -> list[Laid]:
    """
    The items of a ring that stand on a place of the row.
    """
    return [item for item in ring if item.spans(place % PLACES, reach)]


def nearest(ring: list[Laid], place: float) -> Laid:
    return min(ring, key=lambda item: abs((item.middle - place + PLACES / 2) % PLACES - PLACES / 2))


def seam(chosen: str = "ruka 1", form: str = "written") -> on_wheel.Seam:
    return on_wheel.Seam(metrics.STACKS[form], on_wheel.TEXTS[chosen])


def mark(table: on_wheel.Seam, last: str, first: str) -> str:
    """
    How the text takes the pair: ++ at least twice as common as chance, + at least 1.3 times, - at most
    0.7 times, -- at most half, = between, ? too rare to say or a sign the text does not write.
    """
    times = table.times(last, first)
    if times is None:
        return "?"
    if times >= 2:
        return "++"
    if times >= 1.3:
        return "+"
    if times <= 0.5:
        return "--"
    if times <= 0.7:
        return "-"
    return "="


def share(table: on_wheel.Seam, last: str, first: str) -> float:
    return table.pairs[last, first] / table.lasts[last] * 100 if table.lasts[last] else 0.0
