"""
Short programs: one to three steps of a scribe over the wheel of f57v, told the way he enciphers (RemoteFox 2 Nov
2026: "zkusit prostě programy délky 1-3 co nejsou úplně retardované. nastav kolo do nějaké pozice ... vraž písmeno
nebo jednotku někam na kolo. udělej operaci ala najdi znak/část na 1/3/4/2 opiš znak ze 4 pod tím ... pokud je pod
tím mezera, můžeme to celé zahodit"; docs/distributed/vm/wheel_vm2_zadani_2026-10-29.md, "Požadavky 2. 11. 2026").

Setting  per paragraph, the wheel's position (SETTINGS): the cut of the discs (RemoteFox: "řez 0 / 2 / 3": 1234
         nothing turns; 12|34 rings 3 and 4 turn; 123|4 ring 4 turns) and the turn aimed by a beak of the turning
         disc at a place of the row (ring 2; box.wheel.geometry_vm.aim, the drawn angles): 1 + 3 x 68 + 1 x 68 = 273.
Input    the letter's sign on ring 2 (the row of 17, place k of a quarter = letter k: which sign stands for which
         Latin letter is the decryption battery's free substitution, box.battery); in one quarter (`q1` .. `q4`;
         RemoteFox's example: the first) or in any of the four, the scribe's choice (`any`: four homophones).
Steps    from the line through the middle of the sign (the thread from the centre):
           below / above   what the thread crosses on the next ring inward / outward ("pod / nad")
           thread1..4      what the thread crosses on that ring, whatever lies between ("opiš znak ze 4 pod tím"
                           from the row: one step across a gap of ring 3; two `below` stay in the space as well, the
                           same code book when both write, so they merge)
           opposite        what the line crosses across the centre on the same ring ("naproti")
           next2 / prev2   the same sign on ring 2 in the next / previous quarter, the thread now through it
           opposite2       the same sign on ring 2 two quarters on (place + 34 of 68; RemoteFox 2 Nov 2026: "skok na další
                           / předchozí / protější kvadrant"). The quarters start where the row repeats, places 1, 18, 35,
                           52 (box.sources.wheel) and they are not equal: place + 34 lies 186.65 or 173.6 degrees away,
                           so this is not `opposite`, which goes across the centre by angle
           next4 / prev4   on ring 4 the item of the same text nearest a quarter turn on / back
           find1/3/4       the letter's sign on ring 1, 3 or 4: the item that has it nearest the thread (doplněk:
                           "nearest"; RemoteFox said "najdi"), the thread now through that sign
           bench2          last step only: where the hit is a gap, the sign of the row under the thread written in
                           a bench `[X]` (layer 4's bench as the exception, RemoteFox 1 Nov: "opíšeš znak z dalšího
                           kruhu a zapíšeš ho do lavice"; his 2 Nov "pokud je v lavici, tak ho vem z 2"; the wheel
                           has no bench items, so a bench can only be what the scribe writes)
Output   the hit copied: the whole item (`item`), the sign the thread passes through (`sign`), or the run of
         neighbouring marks the item is in (`run`, the item where it is in none). A gap is no output: the letter
         cannot be written under that setting. Rule of the gap, a parameter: `setting` (his words read strictly, "pokud
         je pod tím mezera, můžeme to celé zahodit": a setting where some letter cannot be written is not a setting of
         the program) or `letter` (an extension by the agent: only that letter cannot be written under that setting, a
         setting stands while at least MIN_LETTERS letters can). A program with no setting is dropped. A program whose
         output is the input sign itself is dropped (it writes the plain text).

The wheel is box.wheel.angle_rings: per ring an array by angle (0.1 degree), built once from the scan; a setting
is one shift per disc (cells). A program's table is the composition of the steps over every (setting, letter,
choice), a handful of lookups: the code book [settings, 17, choices] of pieces (ids into the universe of every piece
the programs write). No compiler: the core reads the code book as a world (search.py); tests check the composition
against asm.py's Program 0 tables of layer 1 for the steps both have.
"""

from __future__ import annotations

import hashlib
import itertools
import functools
from dataclasses import dataclass

import numpy as np

from box.wheel import angle_rings
from box.wheel import geometry_vm as geo

ROW_RING = 2
PLACES = 68
QUARTER = 17
NP = 17
CUTS = (("1234", 0), ("12|34", 2), ("123|4", 3))
TURNING = {"12|34": (3, 4), "123|4": (4,)}
THREADS = ("thread1", "thread2", "thread3", "thread4")
QUARTER_JUMPS = {"next2": QUARTER, "prev2": -QUARTER, "opposite2": 2 * QUARTER}
STEPS = ("below", "above", "opposite", *THREADS, *QUARTER_JUMPS, "next4", "prev4", "find1", "find3", "find4", "bench2")
OUTPUTS = ("item", "sign", "run")
INPUTS = ("q1", "q2", "q3", "q4", "any")
GALLOWS = ("k", "t", "f", "p")
MAX_STEPS = 3
GAPS = ("letter", "setting")
MIN_LETTERS = 12
COST = {
    "below": 1,
    "above": 1,
    "opposite": 1,
    "thread1": 1,
    "thread2": 1,
    "thread3": 1,
    "thread4": 1,
    "next2": 1,
    "prev2": 1,
    "opposite2": 1,
    "next4": 2,
    "prev4": 2,
    "find1": 2,
    "find3": 2,
    "find4": 2,
    "bench2": 1,
    "item": 0,
    "sign": 0,
    "run": 1,
    "q1": 0,
    "q2": 0,
    "q3": 0,
    "q4": 0,
    "any": 1,
}


@dataclass(frozen=True)
class Setting:
    """A position of the wheel for a paragraph: the cut, the beak (None: as drawn) and the place of the row it aims at."""

    layout: str
    cut: int
    anchor: geo.Anchor | None
    target: int | None
    rotation: geo.Rotation

    def describe(self) -> str:
        if self.anchor is None:
            return f"cut {self.cut} ({self.layout}), as drawn"
        row = geo.wheel_items()[ROW_RING][self.target].text
        return f"cut {self.cut} ({self.layout}), beak {self.anchor.text} r{self.anchor.ring}:{self.anchor.place} on {row} r2:{self.target}"


@dataclass(frozen=True)
class Program:
    """Input, steps and output; its cost for a human (COST, one point a plain step, two a search)."""

    input: str
    steps: tuple[str, ...]
    output: str

    @property
    def name(self) -> str:
        return "+".join((self.input,) + self.steps + (self.output,))

    @property
    def cost(self) -> int:
        return COST[self.input] + sum(COST[s] for s in self.steps) + COST[self.output]

    @property
    def choices(self) -> int:
        return 4 if self.input == "any" else 1

    def describe(self) -> str:
        words = {
            "below": "pod tím (prstenec dovnitř)",
            "above": "nad tím (prstenec ven)",
            "opposite": "naproti přes střed",
            "thread1": "niť rovnou na 1",
            "thread2": "niť rovnou na 2",
            "thread3": "niť rovnou na 3",
            "thread4": "niť rovnou na 4",
            "next2": "týž znak na 2 v dalším kvadrantu",
            "prev2": "týž znak na 2 v předchozím kvadrantu",
            "opposite2": "týž znak na 2 v protějším kvadrantu",
            "next4": "na 4 týž znak o kvadrant dál",
            "prev4": "na 4 týž znak o kvadrant zpět",
            "find1": "najdi znak na 1",
            "find3": "najdi znak na 3",
            "find4": "najdi znak na 4",
            "bench2": "když mezera: znak řady do lavice",
        }
        start = (
            "znak písmena na 2, kvadrant volí písař"
            if self.input == "any"
            else f"znak písmena na 2, kvadrant {self.input[1]}"
        )
        end = {"item": "opiš položku", "sign": "opiš znak pod nití", "run": "opiš běh značek"}[self.output]
        return " → ".join([start] + [words[s] for s in self.steps] + [end])


@functools.cache
def settings() -> tuple[Setting, ...]:
    out = [Setting("1234", 0, None, None, geo.Rotation.zero("1234"))]
    for layout, cut in CUTS[1:]:
        for anchor in geo.ANCHORS:
            if anchor.ring not in TURNING[layout]:
                continue
            for place in range(PLACES):
                aimed = geo.aim(layout, anchor, (ROW_RING, place))
                out.append(Setting(layout, cut, anchor, place, geo.Rotation.of(layout, aimed)))
    return tuple(out)


def programs(max_steps: int = MAX_STEPS) -> list[Program]:
    """Every program of 1 to max_steps steps that is well formed (bench2 only last), cheapest first."""
    out = []
    for n in range(1, max_steps + 1):
        for steps in itertools.product(STEPS, repeat=n):
            if "bench2" in steps[:-1]:
                continue
            for inp in INPUTS:
                for output in OUTPUTS:
                    out.append(Program(inp, steps, output))
    return sorted(out, key=lambda p: (p.cost, len(p.steps), p.name))


class Wheel:
    """
    The wheel as arrays by angle (box.wheel.angle_rings, built once, shared), the shift of every ring against every
    other under every setting (cells), the universe of pieces the programs write (ids).
    """

    def __init__(self) -> None:
        self.settings = settings()
        self.rings = angle_rings.load()
        self.row = list(self.rings[ROW_RING].texts[:QUARTER])
        self.universe: dict[tuple[str, ...], int] = {}
        scale = angle_rings.CELLS / 360
        turn = np.array(
            [[round(s.rotation.relative(k, 1) * scale) if k else 0 for k in range(5)] for s in self.settings],
            dtype=np.int64,
        )
        self.shift = turn[:, :, None] - turn[:, None, :]
        self.item_id = {k: np.array([self.piece(signs) for signs in r.signs]) for k, r in self.rings.items()}
        width = max(len(signs) for r in self.rings.values() for signs in r.signs)
        self.sign_id = {}
        for k, r in self.rings.items():
            table = np.full((len(r.signs), width), -1, dtype=np.int64)
            for p, signs in enumerate(r.signs):
                for i, sign in enumerate(signs):
                    table[p, i] = self.piece((sign,))
            self.sign_id[k] = table
        self.run_id = {}
        for k, r in self.rings.items():
            ids = self.item_id[k].copy()
            for p, run in enumerate(r.run):
                if run >= 0:
                    ids[p] = self.piece(r.run_signs[run])
            self.run_id[k] = ids
        self.bench_id = {x: self.piece((f"[{x}]",)) for x in GALLOWS}
        self.row_cells = np.array([self.rings[ROW_RING].middles[p][0] for p in range(PLACES)], dtype=np.int64)
        self.occurrences = {k: self.sign_places(k) for k in (1, 3, 4)}
        self.item_middle = {
            k: np.array([m[len(m) // 2] for m in r.middles], dtype=np.int64) for k, r in self.rings.items()
        }

    def piece(self, letters: tuple[str, ...]) -> int:
        return self.universe.setdefault(tuple(letters), len(self.universe))

    def sign_places(self, ring: int) -> list[tuple[np.ndarray, np.ndarray, np.ndarray]]:
        """Per letter (row sign) the items of the ring that have it: places, the sign's index in the item, its cell."""
        r = self.rings[ring]
        out = []
        for letter in self.row:
            found = [
                (p, i, r.middles[p][i]) for p, signs in enumerate(r.signs) for i, s in enumerate(signs) if s == letter
            ]
            out.append(tuple(np.array([f[j] for f in found], dtype=np.int64) for j in range(3)))
        return out


@dataclass
class Position:
    """Every (setting, letter, choice) at once: ring, cell on it, item hit (-1 gap), sign index (-1 none), bench, alive."""

    setting: np.ndarray
    letter: np.ndarray
    ring: np.ndarray
    cell: np.ndarray
    item: np.ndarray
    sign: np.ndarray
    bench: np.ndarray
    alive: np.ndarray

    def copy(self) -> Position:
        return Position(*(getattr(self, f).copy() for f in self.__dataclass_fields__))


def start(wheel: Wheel, inp: str) -> Position:
    quarters = np.arange(4) if inp == "any" else np.array([int(inp[1]) - 1])
    s, letter, q = np.meshgrid(np.arange(len(wheel.settings)), np.arange(NP), quarters, indexing="ij")
    s, letter, q = (x.reshape(-1) for x in (s, letter, q))
    place = letter + QUARTER * q
    n = len(s)
    return Position(
        s,
        letter,
        np.full(n, ROW_RING),
        wheel.row_cells[place],
        place,
        np.zeros(n, np.int64),
        np.full(n, -1),
        np.ones(n, dtype=bool),
    )


def apply(wheel: Wheel, pos: Position, step: str) -> Position:
    out = pos.copy()
    half = angle_rings.CELLS // 2
    if step in ("below", "above", "opposite"):
        for ring in np.unique(pos.ring[pos.alive]).tolist():
            target = ring + 1 if step == "below" else ring - 1 if step == "above" else ring
            m = pos.alive & (pos.ring == ring)
            if target not in geo.RINGS:
                out.alive[m] = False
                continue
            back = half if step == "opposite" else 0
            cross(wheel, out, m, target, pos.cell[m] - wheel.shift[pos.setting[m], target, ring] + back)
        return out
    if step in THREADS:
        target = int(step[-1])
        out.alive &= pos.ring != target
        for ring in np.unique(pos.ring[out.alive]).tolist():
            m = out.alive & (pos.ring == ring)
            cross(wheel, out, m, target, pos.cell[m] - wheel.shift[pos.setting[m], target, ring])
        return out
    if step in QUARTER_JUMPS:
        m = pos.alive & (pos.ring == ROW_RING)
        out.alive &= pos.ring == ROW_RING
        place = (pos.item[m] + QUARTER_JUMPS[step]) % PLACES
        out.item[m] = place
        out.sign[m] = 0
        out.cell[m] = wheel.row_cells[place]
        return out
    if step in ("next4", "prev4"):
        out.alive &= (pos.ring == 4) & (pos.item >= 0)
        texts = wheel.rings[4].texts
        turn = half // 2 if step == "next4" else -(half // 2)
        for k in np.flatnonzero(out.alive).tolist():
            places = [p for p, t in enumerate(texts) if t == texts[pos.item[k]] and p != pos.item[k]]
            if not places:
                out.alive[k] = False
                continue
            mids = wheel.item_middle[4][places]
            best = places[int(np.argmin(circular(mids - (pos.cell[k] + turn))))]
            out.item[k] = best
            out.cell[k] = wheel.item_middle[4][best]
            out.sign[k] = 0 if len(wheel.rings[4].signs[best]) == 1 else -1
        return out
    if step.startswith("find"):
        target = int(step[-1])
        for ring in np.unique(pos.ring[pos.alive]).tolist():
            for letter in range(NP):
                m = pos.alive & (pos.ring == ring) & (pos.letter == letter)
                if not m.any():
                    continue
                places, signs, cells = wheel.occurrences[target][letter]
                if not len(places):
                    out.alive[m] = False
                    continue
                there = pos.cell[m] - wheel.shift[pos.setting[m], target, ring]
                k = np.argmin(circular(cells[None, :] - there[:, None]), axis=1)
                out.ring[m] = target
                out.item[m] = places[k]
                out.sign[m] = signs[k]
                out.cell[m] = cells[k]
        return out
    if step == "bench2":
        row = wheel.rings[ROW_RING]
        gap = pos.alive & (pos.item < 0)
        for ring in np.unique(pos.ring[gap]).tolist():
            m = gap & (pos.ring == ring)
            item = row.item[(pos.cell[m] - wheel.shift[pos.setting[m], ROW_RING, ring]) % angle_rings.CELLS]
            text = [row.texts[p] if p >= 0 else "" for p in item.tolist()]
            out.bench[m] = np.array([GALLOWS.index(x) if x in GALLOWS else -2 for x in text])
        return out
    raise ValueError(f"unknown step {step!r}")


def circular(cells: np.ndarray) -> np.ndarray:
    """The distance of cell differences around the ring."""
    half = angle_rings.CELLS // 2
    return np.abs((cells + half) % angle_rings.CELLS - half)


def cross(wheel: Wheel, out: Position, m: np.ndarray, ring: int, cells: np.ndarray) -> None:
    """The thread at `cells` of `ring` for the elements m: the item it crosses (-1 a gap) and the sign it passes."""
    cells = cells % angle_rings.CELLS
    out.ring[m] = ring
    out.cell[m] = cells
    out.item[m] = wheel.rings[ring].item[cells]
    out.sign[m] = wheel.rings[ring].sign[cells]


def finish(wheel: Wheel, pos: Position, output: str) -> np.ndarray:
    """The piece id of every element, -1 where nothing is written (a gap, no sign, a dead step)."""
    ids = np.full(len(pos.ring), -1, dtype=np.int64)
    hit = pos.alive & (pos.item >= 0)
    for ring in np.unique(pos.ring[hit]).tolist():
        m = hit & (pos.ring == ring)
        if output == "item":
            ids[m] = wheel.item_id[ring][pos.item[m]]
        elif output == "run":
            ids[m] = wheel.run_id[ring][pos.item[m]]
        else:
            ok = m & (pos.sign >= 0)
            ids[ok] = wheel.sign_id[ring][pos.item[ok], np.maximum(pos.sign[ok], 0)]
    bench = pos.alive & (pos.item < 0) & (pos.bench >= 0)
    ids[bench] = np.array([wheel.bench_id[GALLOWS[b]] for b in pos.bench[bench]], dtype=np.int64)
    return ids


class Composer:
    """Code books of programs, the positions after every prefix of steps computed once (a cache by prefix)."""

    def __init__(self, wheel: Wheel) -> None:
        self.wheel = wheel
        self.cache: dict[tuple, Position] = {}

    def position(self, inp: str, steps: tuple[str, ...]) -> Position:
        key = (inp,) + steps
        if key in self.cache:
            return self.cache[key]
        before = start(self.wheel, inp) if not steps else self.position(inp, steps[:-1])
        got = before if not steps else apply(self.wheel, before, steps[-1])
        if len(steps) < MAX_STEPS:
            self.cache[key] = got
        return got

    def codebook(self, program: Program, gap: str = "letter") -> np.ndarray:
        """
        [settings, 17, choices] piece ids, -1 where nothing is written. gap "setting" (his rule read strictly): a
        setting where some letter has no piece in any choice is no setting (all -1); "letter" (the extension): only
        that letter cannot be written under that setting, a setting with fewer than MIN_LETTERS letters is no setting.

        Raises:
            ValueError: An unknown gap rule.
        """
        if gap not in GAPS:
            raise ValueError(f"gap is one of {GAPS}, not {gap!r}")
        ids = finish(self.wheel, self.position(program.input, program.steps), program.output)
        book = ids.reshape(len(self.wheel.settings), NP, program.choices)
        writable = (book >= 0).any(2).sum(1)
        book[writable < (NP if gap == "setting" else MIN_LETTERS)] = -1
        return book


def fingerprint(book: np.ndarray) -> str:
    return hashlib.sha256(np.ascontiguousarray(book, dtype=np.int64).tobytes() + bytes([book.shape[2]])).hexdigest()


def identity(wheel: Wheel, book: np.ndarray) -> bool:
    """The program writes every letter as its own sign of the row (the plain text; f and p of the row as one)."""
    fold = {"p": "f"}
    pieces = {i: p for p, i in wheel.universe.items()}
    own = [fold.get(sign, sign) for sign in wheel.row]
    for letter in range(NP):
        for value in np.unique(book[:, letter, :]).tolist():
            if value >= 0 and tuple(fold.get(x, x) for x in pieces[value]) != (own[letter],):
                return False
    return bool((book >= 0).any())
