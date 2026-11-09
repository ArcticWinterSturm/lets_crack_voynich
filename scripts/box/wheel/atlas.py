"""
The atlas of the wheel of f57v (RemoteFox, 26 Oct 2026): the wheel loaded as rings of items with their readings
(load_wheel, RINGS), every word of the manuscript in its readings (word_readings), the index of pieces by the units
they give (PieceIndex) and the table of paths that write a word, fewest pieces first (PathTable). Taken verbatim
from wheel_atlas.py in phase 1b of the refactor; load_wheel reads the ring table, the alternative transcription and
his readings itself (not through box.sources yet).
"""

from __future__ import annotations

import csv
import itertools
import canon_alphabet as canon
import f57v_drawing as drawing
from pathlib import Path
from f57v_reading import RED
from dataclasses import field
from collections import Counter
from f57v_reading import CENTRE
from f57v_reading import joined
from f57v_reading import doubted
from dataclasses import dataclass

RING_TABLE = Path("f57v_prstence.tsv")
RINGS = ("1", "2", "3", "4")
RING_ORDER = ("vně", "1", "2", "3", "4", "střed")
ROW_LENGTH = 17
KIND_CZ = {"whole": "celá", "start": "začátek", "end": "konec", "inner": "uvnitř"}
Units = tuple[str, ...]
Cost = tuple[int, int, int, int, int, int]
ZERO: Cost = (0, 0, 0, 0, 0, 0)
GAP_COST: Cost = (1, 1, 1, 1, 1, 0)


def load_wheel() -> Wheel:
    """The items of the four rings in RemoteFox's reading, the centre and the word outside, with their geometry."""
    with RING_TABLE.open(encoding="utf-8") as table:
        rows = list(csv.DictReader(table, delimiter="\t"))
    raw = {f"prstenec{ring}": [(row["text"], float(row["uhel_zacatku"]), float(row["uhel_konce"])) for row in rows if row["prstenec"] == ring] for ring in RINGS}
    read = joined(raw)
    items: list[Item] = []
    for ring in RINGS:
        name = f"prstenec{ring}"
        for number, (text, start, end) in enumerate(read[name], 1):
            mark = ring != "2" and ((name, text) in RED or len(canon.GLYPHS.findall(text)) == 1)
            items.append(Item(ring, number, text, start, end, mark, doubted(name, (text, start, end))))
    centre = [(text, start, end) for text, start, end, _ in drawing.ALONG] + [(text, angle, angle) for text, angle, *_ in drawing.RAYS]
    for number, (text, start, end) in enumerate(sorted(centre, key=lambda c: c[1]), 1):
        for part in CENTRE.get(text, text).split():
            items.append(Item("střed", number, part, start, end, False, False))
    items.append(Item("vně", 1, drawing.OUTSIDE[0], drawing.OUTSIDE[1], drawing.OUTSIDE[1], False, False))
    return Wheel(items)


def word_readings(variants: tuple[str, ...], rs_hook: bool) -> list[Reading]:
    """Every reading of every variant of a word in the units of the canon, with what each reading chose."""
    out: dict[Units, Reading] = {}
    for variant in variants:
        for units, notes in expand(variant, rs_hook):
            out.setdefault(units, Reading(variant, units, notes))
    return list(out.values())


def expand(written: str, rs_hook: bool = False) -> list[tuple[Units, tuple[str, ...]]]:
    """
    The readings of a word as written (EVA) as flat runs of units, each with a note per unit of the written word
    that had alternatives ("r→s" under rs_hook; under the canon ch, sh and a bench gallows have one reading).
    """
    positions = canon.unit_readings(written, rs_hook=rs_hook)
    labels = written_units(written)
    if len(labels) != len(positions):
        raise ValueError(f"{written!r}: {len(labels)} written units against {len(positions)} positions of the canon")

    out = []
    for choice in itertools.product(*positions):
        units = tuple(unit for alternative in choice for unit in alternative)
        notes = tuple(f"{label}→{render(alternative)}" for label, alternative, alternatives in zip(labels, choice, positions) if len(alternatives) > 1)
        out.append((units, notes))
    return out


def written_units(written: str) -> list[str]:
    """The written units one per position of canon.unit_readings (a bare c and the gallows after it are one)."""
    units = canon.UNIT.findall(written)
    out, i = [], 0
    while i < len(units):
        if units[i] == "c" and i + 1 < len(units) and units[i + 1] in canon.GALLOWS:
            out.append(units[i] + units[i + 1])
            i += 2
            continue
        out.append(units[i])
        i += 1
    return out


def relation(a: Place, b: Place, wheel: Wheel) -> dict:
    """How place b lies against place a: same item, same ring and items apart, degrees and places of the row apart, same ray."""
    x, y = a.item, b.item
    out = {"same_item": x is y, "same_ring": x.ring == y.ring, "delta_degrees": round(clockwise(x.mid, y.mid), 2), "same_ray": overlapping(x, y) and x.ring != y.ring}
    out["delta_items"] = None
    if x.ring == y.ring and x.ring in RINGS:
        n = wheel.ring_size(x.ring)
        delta = (y.number - x.number) % n
        out["delta_items"] = delta - n if delta > n // 2 else delta
    rx, ry = wheel.row_index(x.mid), wheel.row_index(y.mid)
    delta_row = (ry - rx) % (4 * ROW_LENGTH)
    out["delta_row_places"] = delta_row - 4 * ROW_LENGTH if delta_row > 2 * ROW_LENGTH else delta_row
    out["same_row_place"] = (rx - ry) % ROW_LENGTH == 0
    return out


def clockwise(a: float, b: float) -> float:
    """Degrees from a to b clockwise, in (-180, 180]."""
    d = (b - a) % 360
    return d - 360 if d > 180 else d


def overlapping(x: Item, y: Item) -> bool:
    """Whether the angular spans of two items overlap (a single angle counts as a span of zero)."""
    return x.covers(y.mid) or y.covers(x.mid) or x.covers(y.start) or x.covers(y.end)


def render(units: Units) -> str:
    return "".join(f"({ord(u[0]) - canon.PRIVATE_USE})" if len(u) == 1 and ord(u[0]) >= canon.PRIVATE_USE else u for u in units)


def fmt_angle(angle: float) -> str:
    return f"{angle:.1f}°".replace(".", ",")


def fmt_signed(value: float) -> str:
    return f"{value:+.1f}".replace(".", ",")


@dataclass
class Item:
    """One item of the wheel: ring, number along the ring, text in RemoteFox's reading, angles, its readings in units."""

    ring: str
    number: int
    text: str
    start: float
    end: float
    mark: bool
    doubted: bool
    readings: list[tuple[Units, tuple[str, ...]]] = field(default_factory=list)

    def __post_init__(self) -> None:
        self.readings = expand(self.text)

    @property
    def id(self) -> str:
        if self.ring in RINGS:
            return f"P{self.ring}#{self.number}"
        return f"S{self.number}:{self.text}" if self.ring == "střed" else "V:dairal"

    @property
    def span(self) -> float:
        return (self.end - self.start) % 360

    @property
    def mid(self) -> float:
        return (self.start + self.span / 2) % 360

    def covers(self, angle: float) -> bool:
        return (angle - self.start) % 360 <= self.span

    def shown_text(self) -> str:
        return self.text.replace("@", "").replace(";", "") if self.text.startswith("@") else self.text

    def label(self) -> str:
        prefix = {"střed": "S", "vně": "V"}.get(self.ring, f"P{self.ring}")
        where = f"#{self.number} " if self.ring in RINGS else ""
        extra = ""
        if self.ring == "2":
            extra = f", řada {(self.number - 1) % ROW_LENGTH + 1}/{(self.number - 1) // ROW_LENGTH + 1}"
        return f"{prefix} {where}({fmt_angle(self.start).rstrip('°')}°{extra}) `{self.shown_text()}`"

    def record(self) -> dict:
        return {"type": "item", "id": self.id, "ring": self.ring, "number": self.number, "text": self.text, "start": self.start, "end": self.end, "mid": round(self.mid, 2), "mark": self.mark, "doubted": self.doubted, "readings": [render(units) for units, _ in self.readings]}


@dataclass
class Wheel:
    """The items and their geometry against each other."""

    items: list[Item]

    def __post_init__(self) -> None:
        self.by_ring = {ring: [i for i in self.items if i.ring == ring] for ring in RING_ORDER}
        row = self.by_ring["2"]
        self.start_line = (row[-1].end + clockwise(row[-1].end, row[0].start) / 2) % 360
        self.beaks = [i for i in self.items if i.ring in RINGS and "v" in i.text]
        self._geometry: dict[str, dict] = {}
        for item in self.items:
            self._geometry[item.id] = self.compute_geometry(item)

    def ring_size(self, ring: str) -> int:
        return len(self.by_ring[ring])

    def row_index(self, angle: float) -> int:
        """The place of the row of seventeen nearest by angle, 0 to 67."""
        row = self.by_ring["2"]
        return min(range(len(row)), key=lambda k: abs(clockwise(row[k].mid, angle)))

    def quarter_by_row(self, angle: float) -> int:
        """The quarter of the row whose span (from the gap before its first sign to the gap after its last) holds the angle."""
        row = self.by_ring["2"]
        bounds = []
        for q in range(4):
            first, last = row[q * ROW_LENGTH], row[q * ROW_LENGTH + ROW_LENGTH - 1]
            before = row[q * ROW_LENGTH - 1]
            after = row[(q * ROW_LENGTH + ROW_LENGTH) % len(row)]
            bounds.append(((before.end + clockwise(before.end, first.start) / 2) % 360, (last.end + clockwise(last.end, after.start) / 2) % 360))
        for q, (lo, hi) in enumerate(bounds, 1):
            if (angle - lo) % 360 < (hi - lo) % 360:
                return q
        raise ValueError(f"angle {angle} in no quarter")

    def geometry(self, item: Item) -> dict:
        return self._geometry[item.id]

    def compute_geometry(self, item: Item) -> dict:
        row = self.by_ring["2"]
        r = self.row_index(item.mid)
        sign = row[r]
        geo: dict = {"quarter": self.quarter_by_row(item.mid), "from_start": round((item.mid - self.start_line) % 360, 2)}
        geo["row"] = {"id": sign.id, "place": r % ROW_LENGTH + 1, "quarter": r // ROW_LENGTH + 1, "index": r, "delta": round(clockwise(sign.mid, item.mid), 2)}
        geo["row_text"] = f"`{sign.shown_text()}` {r % ROW_LENGTH + 1}/{r // ROW_LENGTH + 1}"
        ring = self.by_ring[item.ring]
        if item.ring in RINGS:
            k = ring.index(item)
            before, after = ring[k - 1], ring[(k + 1) % len(ring)]
            geo["prev"], geo["next"] = before.id, after.id
            geo["prev_text"], geo["next_text"] = f"`{before.shown_text()}`", f"`{after.shown_text()}`"
        else:
            geo["prev"] = geo["next"] = None
            geo["prev_text"] = geo["next_text"] = "–"
        place = RING_ORDER.index(item.ring)
        for key, other in (("out", place - 1), ("in", place + 1)):
            on_ray = self.on_ray(RING_ORDER[other], item) if 0 <= other < len(RING_ORDER) else []
            geo[key] = [i.id for i in on_ray]
            geo[f"{key}_text"] = " ".join(f"`{i.shown_text()}`" for i in on_ray) or "–"
        geo["marks_before"], geo["marks_after"] = self.marks_around(item)
        geo["marks_before_text"] = self.marks_text(geo["marks_before"], item)
        geo["marks_after_text"] = self.marks_text(geo["marks_after"], item)
        beak = min((b for b in self.beaks if b is not item), key=lambda b: abs(clockwise(item.mid, b.mid)))
        geo["beak"] = {"id": beak.id, "delta": round(clockwise(item.mid, beak.mid), 2)}
        geo["beak_text"] = f"P{beak.ring} `{beak.shown_text()}` {fmt_signed(geo['beak']['delta'])}°"
        head = min(drawing.FIGURES, key=lambda f: abs(clockwise(item.mid, f[0])))[0]
        geo["figure"] = {"angle": head, "delta": round(clockwise(head, item.mid), 2)}
        return geo

    def on_ray(self, ring: str, item: Item) -> list[Item]:
        if ring == "střed":
            return [i for i in self.by_ring[ring] if i.covers(item.mid) or (i.span == 0 and abs(clockwise(i.mid, item.mid)) <= item.span / 2 + 3)]
        if ring == "vně":
            return [i for i in self.by_ring[ring] if item.covers(i.mid)]
        if item.ring == "střed" and item.span == 0:
            return [i for i in self.by_ring[ring] if i.covers(item.mid)]
        return [i for i in self.by_ring[ring] if overlapping(i, item)]

    def marks_around(self, item: Item) -> tuple[list[str], list[str]]:
        """
        The nearest run of marks before and after the item on its ring (rings 1, 3, 4), the item's own run excluded;
        a run does not cross the start of the ring (the drawn line).
        """
        if item.ring not in ("1", "3", "4"):
            return [], []
        ring = self.by_ring[item.ring]
        k = ring.index(item)
        inside = range(len(ring))
        out = []
        for step in (-1, 1):
            j = k + step
            while j in inside and not ring[j].mark:
                j += step
            run = []
            while j in inside and ring[j].mark:
                run.append(ring[j])
                j += step
            out.append([i.id for i in (reversed(run) if step < 0 else run)])
        return out[0], out[1]

    def marks_text(self, ids: list[str], item: Item) -> str:
        if not ids:
            return "–"
        found = [i for i in self.items if i.id in ids]
        delta = clockwise(item.mid, found[len(found) // 2].mid)
        return f"`{' '.join(i.shown_text() for i in found)}` {fmt_signed(delta)}°"


@dataclass(frozen=True)
class Place:
    """One place on the wheel that gives a piece: the item, the reading of the item, the units [start:end], forwards or backwards."""

    item: Item
    reading: int
    start: int
    end: int
    backward: bool

    @property
    def kind(self) -> str:
        n = len(self.item.readings[self.reading][0])
        if self.start == 0 and self.end == n:
            return "whole"
        if self.start == 0:
            return "start"
        return "end" if self.end == n else "inner"

    @property
    def letter(self) -> bool:
        if self.item.mark or self.item.ring == "2":
            return True
        return self.end - self.start == 1 and self.kind != "whole"

    @property
    def cost(self) -> Cost:
        return (0, 1, int(self.letter), int(self.kind != "whole"), int(self.kind == "inner"), int(self.backward))

    def part_cz(self) -> str:
        units = self.item.readings[self.reading][0]
        n = len(units)
        span = f"{self.start + 1}" if self.end - self.start == 1 else f"{self.start + 1}–{self.end}"
        text = KIND_CZ[self.kind] if self.kind == "whole" else f"{KIND_CZ[self.kind]} {span} z {n}"
        if self.backward:
            text = "pozpátku, " + text
        if len(self.item.readings) > 1:
            text += f", položka čtena `{render(units)}`"
        return text

    def short(self) -> str:
        return f"{self.item.label()} [{self.part_cz()}]"

    def record(self) -> dict:
        return {"item": self.item.id, "reading": render(self.item.readings[self.reading][0]), "start": self.start, "end": self.end, "kind": self.kind, "backward": self.backward}


class PieceIndex:
    """Every run of units of every reading of every item, forwards and backwards, to the places that give it."""

    def __init__(self, wheel: Wheel) -> None:
        self.wheel = wheel
        self.forward: dict[Units, list[Place]] = {}
        self.backward: dict[Units, list[Place]] = {}
        for item in wheel.items:
            for r, (units, _) in enumerate(item.readings):
                n = len(units)
                for i in range(n):
                    for j in range(i + 1, n + 1):
                        piece = units[i:j]
                        add_place(self.forward, piece, Place(item, r, i, j, False))
                        if j - i > 1:
                            add_place(self.backward, tuple(reversed(piece)), Place(item, r, i, j, True))
        for found in (*self.forward.values(), *self.backward.values()):
            found.sort(key=lambda p: (p.cost, RING_ORDER.index(p.item.ring), p.item.number))

    def __contains__(self, piece: Units) -> bool:
        return piece in self.forward or piece in self.backward

    def places(self, piece: Units, backward: bool) -> list[Place]:
        out = list(self.forward.get(piece, ()))
        if backward:
            out += self.backward.get(piece, [])
            out.sort(key=lambda p: (p.cost, RING_ORDER.index(p.item.ring), p.item.number))
        return out

    def size(self, backward: bool) -> int:
        return len(set(self.forward) | (set(self.backward) if backward else set()))


def add_place(index: dict[Units, list[Place]], piece: Units, place: Place) -> None:
    found = index.setdefault(piece, [])
    if place not in found:
        found.append(place)


class PathTable:
    """The pieces of one reading of a word (every edge i -> j with its best cost) and the least cost from each position to the end."""

    def __init__(self, reading: Reading, index: PieceIndex, backward: bool, letters: bool) -> None:
        self.reading = reading
        units = reading.units
        n = len(units)
        self.n = n
        self.edges: dict[int, list[tuple[int, Cost]]] = {i: [] for i in range(n)}
        for i in range(n):
            for j in range(i + 1, n + 1):
                places = index.places(units[i:j], backward)
                if not letters:
                    places = [p for p in places if not p.letter]
                if places:
                    self.edges[i].append((j, places[0].cost))
                elif j == i + 1 and letters:
                    self.edges[i].append((j, GAP_COST))
        self.least_from: list[tuple[int, int] | None] = [None] * (n + 1)
        self.least_from[n] = (0, 0)
        for i in range(n - 1, -1, -1):
            options = [(c[0] + self.least_from[j][0], c[1] + self.least_from[j][1]) for j, c in self.edges[i] if self.least_from[j] is not None]
            self.least_from[i] = min(options) if options else None
        self.reachable = self.least_from[0] is not None
        self.least = self.least_from[0]

    def count(self, gaps: int, pieces: int) -> int:
        """The number of decompositions of this reading with exactly these missing signs and pieces."""
        table: list[Counter] = [Counter() for _ in range(self.n + 1)]
        table[self.n][(0, 0)] = 1
        for i in range(self.n - 1, -1, -1):
            for j, cost in self.edges[i]:
                for (g, p), k in table[j].items():
                    if g + cost[0] <= gaps and p + cost[1] <= pieces:
                        table[i][(g + cost[0], p + cost[1])] += k
        return table[0][(gaps, pieces)]

    def paths(self, gaps: int, max_pieces: int, limit: int) -> list[Path_]:
        out: list[Path_] = []
        stack: list[tuple[int, tuple[int, ...], Cost]] = [(0, (0,), ZERO)]
        while stack and len(out) < limit:
            i, bounds, cost = stack.pop()
            if i == self.n:
                out.append(Path_(self.reading, bounds, cost))
                continue
            for j, edge in self.edges[i]:
                rest = self.least_from[j]
                if rest is None:
                    continue
                total = tuple(a + b for a, b in zip(cost, edge))
                if total[0] + rest[0] == gaps and total[1] + rest[1] <= max_pieces:
                    stack.append((j, bounds + (j,), total))
        return out


@dataclass
class Path_:
    """One decomposition: the reading and the cuts, its summed cost, and (after choose_places) the place of every piece."""

    reading: Reading
    bounds: tuple[int, ...]
    cost: Cost
    chosen: list[Place | None] = field(default_factory=list)
    alternatives: list[int] = field(default_factory=list)

    @property
    def pieces(self) -> list[Units]:
        return [self.reading.units[a:b] for a, b in itertools.pairwise(self.bounds)]

    @property
    def gaps(self) -> int:
        return self.cost[0]

    @property
    def letters(self) -> int:
        return self.cost[2]

    def choose_places(self, index: PieceIndex, backward: bool) -> None:
        """The place of every piece: the best part first, then the nearest by angle to the place before it."""
        self.chosen, self.alternatives = [], []
        previous: Place | None = None
        for piece in self.pieces:
            places = index.places(piece, backward)
            if not places:
                self.chosen.append(None)
                self.alternatives.append(0)
                previous = None
                continue
            best = places[0].cost
            tied = [p for p in places if p.cost == best]
            if previous is not None:
                tied.sort(key=lambda p: abs(clockwise(previous.item.mid, p.item.mid)))
            previous = tied[0]
            self.chosen.append(previous)
            self.alternatives.append(len(places))

    def text(self, md: bool = False) -> str:
        parts = []
        for piece, place in zip(self.pieces, self.chosen):
            shown = f"`{render(piece)}`" if md else render(piece)
            parts.append(f"{shown} ← není na kole" if place is None else f"{shown} ← {place.short() if md else plain(place.short())}")
        reading = f" [čtení {', '.join(self.reading.notes)}]" if self.reading.notes and not md else ""
        return " + ".join(parts) + reading

    def record(self, word: Word, source: str, run: str, rank: int, wheel: Wheel) -> dict:
        relations = []
        for k in range(1, len(self.chosen)):
            a, b = self.chosen[k - 1], self.chosen[k]
            if a is not None and b is not None:
                relations.append({"from": k - 1, "to": k, **relation(a, b, wheel)})
        return {
            "type": "path",
            "source": source,
            "word": word.eva,
            "run": run,
            "rank": rank,
            "variant": self.reading.variant,
            "reading": render(self.reading.units),
            "reading_notes": list(self.reading.notes),
            "pieces": [{"units": render(piece), "place": None if place is None else place.record(), "places": n, "letter": place is not None and place.letter} for piece, place, n in zip(self.pieces, self.chosen, self.alternatives)],
            "relations": relations,
        }


def plain(text: str) -> str:
    return text.replace("`", "")


@dataclass
class Reading:
    """One reading of one variant of a word: its units and what it chose where the canon has alternatives."""

    variant: str
    units: Units
    notes: tuple[str, ...]


@dataclass
class Word:
    """A word to decompose: shown as its main EVA, every variant, as written, how often and where."""

    eva: str
    variants: tuple[str, ...]
    written: str
    note: str
    count: int = 0
    loci: list[str] = field(default_factory=list)
    block: str = ""
