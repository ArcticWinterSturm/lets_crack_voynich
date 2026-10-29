"""
The wheel of f57v as two wheels, in two geometries.

angle: the drawing as it stands. An inner item with middle m, the inner wheel turned by T degrees
       clockwise, stands under the outer place m + T.
count: buckets. Every ring is cut into equal cells, the start bar is a cell of rings 1, 3 and 4:
       ring1 52 cells, row 68, ring3 32, ring4 36, so every quarter holds 13, 17, 8 and 9 cells.
       A place is a fraction of the full turn; the middle of cell c of a ring of n cells is (c + 0.5) / n.
       Item i of a ring sits in cell i + 1 (cell 0 is the start bar); row sign i sits in row cell i.

A dealt wheel (null c) keeps the places and deals the texts anew: marks among mark places, words
among word places. Places never change, so the lookups by angle are tables in tenths of a degree.
"""

from __future__ import annotations

import random
from common import PACK

ROW_ORDER = ["o", "l", "d", "r", "v", "x", "k", "m", "f", "169v", "t", "r?", "170", "171", "y", "c", "172"]
PLACE = {sign: at for at, sign in enumerate(ROW_ORDER)}
PLACE.update({"p": 8, "169": 9, "195": 16})
CELLS = {"ring1": 52, "row": 68, "ring3": 32, "ring4": 36}
NEAR = 6.0


def gap(first: float, second: float) -> float:
    """
    Smallest distance of two angles.
    """
    return abs((first - second + 180) % 360 - 180)


def nearest_row() -> list[int]:
    row = PACK["row"]
    return [min(range(68), key=lambda cell: gap(row[cell]["middle"], tenth / 10)) for tenth in range(3600)]


def item_at(name: str) -> list[int | None]:
    """
    For every tenth of a degree the item whose ink covers it, else the nearest middle within NEAR degrees.
    """
    items = PACK[name]
    table: list[int | None] = []
    for tenth in range(3600):
        where = tenth / 10
        found = None
        for item in items:
            if (where - item["start"]) % 360 <= (item["end"] - item["start"]) % 360:
                found = item["index"]
                break
        if found is None:
            nearest = min(items, key=lambda item: gap(item["middle"], where))
            found = nearest["index"] if gap(nearest["middle"], where) <= NEAR else None
        table.append(found)
    return table


ROW_AT = nearest_row()
ITEM_AT = {name: item_at(name) for name in ("ring1", "ring3", "ring4")}
ROW_MIDDLE = [cell["middle"] for cell in PACK["row"]]
MIDDLE = {name: [item["middle"] for item in PACK[name]] for name in ("ring1", "ring3", "ring4")}
KIND = {name: [item["kind"] for item in PACK[name]] for name in ("ring1", "ring3", "ring4")}


class Wheel:
    def __init__(self, texts: dict[str, list[str]] | None = None) -> None:
        self.texts = {name: [item["text"] for item in PACK[name]] for name in ("ring1", "ring3", "ring4")}
        if texts:
            self.texts.update(texts)
        self.where: dict[tuple[str, str], int | None] = {}

    def dealt(self, rng: random.Random, names: tuple[str, ...] = ("ring1", "ring3", "ring4")) -> "Wheel":
        """
        Null c: marks dealt among mark places, words among word places, ring by ring.
        """
        texts = {}
        for name in names:
            new = list(self.texts[name])
            for kind in ("mark", "word"):
                places = [at for at, what in enumerate(KIND[name]) if what == kind]
                pool = [new[at] for at in places]
                rng.shuffle(pool)
                for at, text in zip(places, pool):
                    new[at] = text
            texts[name] = new
        return Wheel(texts)

    def first(self, name: str, text: str) -> int | None:
        """
        The first item of the ring, clockwise from its start bar, that reads so.
        """
        key = (name, text)
        if key not in self.where:
            try:
                self.where[key] = self.texts[name].index(text)
            except ValueError:
                self.where[key] = None
        return self.where[key]

    def text(self, name: str, item: int) -> str:
        return self.texts[name][item]

    def every(self, name: str, text: str) -> list[int]:
        """
        Every item of the ring that reads so.
        """
        key = (name, text, "all")
        if key not in self.where:
            self.where[key] = frozenset(at for at, other in enumerate(self.texts[name]) if other == text)
        return self.where[key]

    def turn(self, geometry: str, row_cell: int, name: str, item: int) -> float:
        """
        The turn of the inner wheel that puts the item of an inner ring under the row cell.
        """
        if geometry == "angle":
            return (ROW_MIDDLE[row_cell] - MIDDLE[name][item]) % 360
        return ((row_cell + 0.5) / 68 - (item + 1.5) / CELLS[name]) % 1.0

    def step(self, geometry: str) -> float:
        """
        One place of the row.
        """
        return 360 / 68 if geometry == "angle" else 1 / 68

    def row_over(self, geometry: str, name: str, item: int, turn: float) -> int:
        """
        The row cell that stands over the middle of an inner item.
        """
        if geometry == "angle":
            return ROW_AT[int(round(((MIDDLE[name][item] + turn) % 360) * 10)) % 3600]
        return int((((item + 1.5) / CELLS[name] + turn) % 1.0) * 68) % 68

    def under_row(self, geometry: str, name: str, row_cell: int, turn: float) -> int | None:
        """
        The item of an inner ring that stands under the middle of a row cell; None for the start bar
        (count) or when no ink is nearer than NEAR degrees (angle).
        """
        if geometry == "angle":
            return ITEM_AT[name][int(round(((ROW_MIDDLE[row_cell] - turn) % 360) * 10)) % 3600]
        cell = int((((row_cell + 0.5) / 68 - turn) % 1.0) * CELLS[name]) % CELLS[name]
        return cell - 1 if cell else None

    def ring1_over(self, geometry: str, row_cell: int) -> int | None:
        """
        The item of ring 1 over a row cell (both on the outer wheel, nothing turns).
        """
        if geometry == "angle":
            return ITEM_AT["ring1"][int(round(ROW_MIDDLE[row_cell] * 10)) % 3600]
        cell = int((row_cell + 0.5) / 68 * 52) % 52
        return cell - 1 if cell else None

    def sign_of(self, row_cell: int) -> str:
        return ROW_ORDER[row_cell % 17]


if __name__ == "__main__":
    wheel = Wheel()
    o = wheel.first("ring4", "o")
    print("first o of ring4:", o, MIDDLE["ring4"][o])
    for quarter in range(4):
        print("o under y of quarter", quarter, "T =", round(wheel.turn("angle", quarter * 17 + PLACE["y"], "ring4", o), 1))
    third_y = [at for at, text in enumerate(wheel.texts["ring4"]) if text == "y"][2]
    print("third y of ring4 under first o of row: T =", round(wheel.turn("angle", PLACE["o"], "ring4", third_y), 1))
    widths = [(PACK["row_quarter_starts"][(q + 1) % 4] - PACK["row_quarter_starts"][q]) % 360 for q in range(4)]
    print("row quarters by angle start at", PACK["row_quarter_starts"], "widths", [round(width, 1) for width in widths])
    for name in ("ring1", "ring3", "ring4"):
        items = PACK[name]
        count = len(items)
        for label, cut in (("bar a cell at the start", lambda index: (index + 1) * 4 // (count + 1)), ("no bar cell", lambda index: index * 4 // count)):
            cuts = [index for index in range(1, count) if cut(index) != cut(index - 1)]
            bars = []
            for index in cuts:
                before, after = items[index - 1], items[index]
                bars.append(round((before["end"] + ((after["start"] - before["end"]) % 360) / 2) % 360, 1))
            start = round((items[-1]["end"] + ((items[0]["start"] - items[-1]["end"]) % 360) / 2) % 360, 1)
            edges = [start] + bars
            spans = [round((edges[(q + 1) % 4] - edges[q]) % 360, 1) for q in range(4)]
            held = [sum(cut(index) == q for index in range(count)) for q in range(4)]
            print(f"{name}: {count} items; by count ({label}) the quarters hold {held} items, start at {edges} and are {spans} degrees wide")
        by_angle = [sum(item["quarter_by_row_angle"] == q for item in items) for q in range(4)]
        print(f"{name}: by the angle of the row quarters the quarters hold {by_angle} items")
    print("count geometry, wheel as drawn (turn 0): row sign over ring4 items of the first quarter:")
    print("  " + ", ".join(f"{wheel.text('ring4', item)}<{wheel.sign_of(wheel.row_over('count', 'ring4', item, 0.0))}" for item in range(9)))
    print("angle geometry, wheel as drawn: ", ", ".join(f"{wheel.text('ring4', item)}<{wheel.sign_of(wheel.row_over('angle', 'ring4', item, 0.0))}" for item in range(9)))
