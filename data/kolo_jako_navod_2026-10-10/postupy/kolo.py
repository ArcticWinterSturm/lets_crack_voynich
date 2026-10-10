"""
The wheel of f57v as two discs for the hand runs of the procedures of use.

Outer disc: ring 1 and the row of seventeen (ring 2). Inner disc: ring 3, ring 4 and the centre. Items and
angles are those of isolog/pack.json (our reading; angles clockwise from the top, in degrees). A turn of +d
degrees carries every item of the inner disc d degrees clockwise.

Nothing is counted here; other scripts of this folder import it.
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path

HERE = Path(__file__).parent
PACK = HERE.parent.parent / "isolog" / "pack.json"
BAR = 304.3
SPOKES = {"aralarar": 57.2, "okeely": 134.6, "ocfhor okear": 225.5, "arkaldy": 327.2}
ARCS = {"otodaram": (43.0, 72.0), "oparairdly": (124.0, 156.0), "olkeedal": (196.0, 226.0), "otardaly": (255.0, 306.0)}


@dataclass(frozen=True)
class Item:
    ring: str
    index: int
    text: str
    kind: str
    start: float
    middle: float
    end: float

    def turned(self, by: float) -> Item:
        return Item(self.ring, self.index, self.text, self.kind, (self.start + by) % 360, (self.middle + by) % 360, (self.end + by) % 360)

    @property
    def width(self) -> float:
        return (self.end - self.start) % 360


def pack() -> dict:
    return json.loads(PACK.read_text())


def ring(name: str) -> list[Item]:
    found = pack()
    if name == "row":
        return [Item("row", item["index"], item["sign"], "row", item["start"], item["middle"], item["end"]) for item in found["row"]]

    return [Item(name, item["index"], item["text"], item["kind"], item["start"], item["middle"], item["end"]) for item in found[name]]


def inner(by: float) -> dict[str, list[Item]]:
    return {name: [item.turned(by) for item in ring(name)] for name in ("ring3", "ring4")}


def outer() -> dict[str, list[Item]]:
    return {name: ring(name) for name in ("ring1", "row")}


def covers(item: Item, angle: float, reach: float = 0.0) -> bool:
    return (angle - item.start + reach) % 360 <= item.width + 2 * reach


def apart(one: float, other: float) -> float:
    return abs((one - other + 180) % 360 - 180)


def on_ray(items: list[Item], angle: float, reach: float = 0.0) -> list[Item]:
    return [item for item in items if covers(item, angle, reach)]


def nearest(items: list[Item], angle: float) -> Item:
    return min(items, key=lambda item: apart(item.middle, angle))


def row_place(item: Item) -> int:
    return item.index % 17 + 1


def row_quarter(item: Item) -> int:
    return item.index // 17 + 1


def said(item: Item) -> str:
    return f"[{item.text}]" if item.kind == "mark" else item.text
