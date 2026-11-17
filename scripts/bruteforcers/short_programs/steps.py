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
         RemoteFox's example: the first), in any of the four, the scribe's choice (`any`: four homophones), or in the
         quarter a walk stands on (RemoteFox 3 Nov 2026: "stav = posouváš se po kvadrantech"; Walk, walks()).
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
         output is the input sign itself is dropped (it writes the plain text). A fixed cut (FIXED_CUTS, fixed_cut) is
         an output too: the item hit always cut by one rule (by where the thread falls, a window around it, a length
         from the item's edge), a family of its own; the wheel needs its table (Wheel(fixed_cuts=True)).
         A span (SPANS, Composer.span_book; RemoteFox 5-6 Nov 2026: "jezdíš po kole ... nití ... a podle toho kam ti
         padne odřízneš", "písmeno expanduje na 1-10 písmen", no filler) is an output that depends on the next letter
         too: the run of signs of the output ring clockwise from the thread of letter i to the thread of letter i + 1,
         across the items and the gaps between them, 1 to SPAN_MAX signs (further or nothing between: the letter cannot
         be written there). The last letter of a word, an axis: `span_next` up to the thread of the next word's first
         letter, `span_one` the one sign after its thread, `span_item` from its thread to the end of that sign's item.
         `arc_*` the same tails, the span the shorter way (the agent of the wheel 6 Nov 2026: "kratší cestou"): the arc
         between the two threads that is at most half the circle, read clockwise from the thread that comes first, so
         a span to an earlier letter ends on the letter's own thread instead of starting there; a doubled letter (both
         threads one) copies the one sign after its thread instead of being lost (the same agent: "zdvojené písmeno
         neztrácej").
         `beak_*` ends the run at a beak instead (item 2 of the wheel thread's plan, from his "opisovat kam míří který
         zobáček ... opticky"): from the letter's thread clockwise up to the nearest `v` of the same ring, the `v` not
         written (`beak_v`), or the nearest `v` or numbered sign (`beak_sign`); 1 to SPAN_MAX signs or the letter
         cannot be written there. It does not depend on the next letter: every column, the tail too, is the same run.
         The book is [settings, 17, 17 + 1]: the column is the next letter, the last one the tail.

Point    where inside the letter's sign of the row the scribe lays the thread (RemoteFox 7 Nov 2026 through Fable: "souhlasím,
         že to není žádná nepřesnost", the point carries text; 1 Nov: "defaultně bych šel na střed znaku"): Wheel(points=...)
         makes it his choice at every letter among POINTS (the first and last cell of the sign's arc, its middle;
         the signs of the row are 1.5 to 6.9 degrees wide, median 2.6, the places 5.3 apart). The choice multiplies the
         choices of a code book: [settings, 17, quarters x points (x cuts)], the quarter slowest, so a walk's book keeps
         its four blocks. A jump to another quarter keeps the point. Without points (None) the one point is the aim's,
         as before; points=("middle",) writes the same books bit for bit (thread_point_gate.py).

The wheel is box.wheel.angle_rings: per ring an array by angle (0.1 degree), built once from the scan; a setting
is one shift per disc (cells). A program's table is the composition of the steps over every (setting, letter,
choice), a handful of lookups: the code book [settings, 17, choices] of pieces (ids into the universe of every piece
the programs write). No compiler: the core reads the code book as a world (search.py); tests check the composition
against asm.py's Program 0 tables of layer 1 for the steps both have.
"""

from __future__ import annotations

import math
import hashlib
import functools
import itertools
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
CENTRE_STEPS = {"thread0": angle_rings.CENTRE_ARCS, "ray0": angle_rings.CENTRE_RAYS}
CENTRE_TURN_AS = (4, 1, 2, 3, 4, 1, 4)
QUARTER_JUMPS = {"next2": QUARTER, "prev2": -QUARTER, "opposite2": 2 * QUARTER}
STEPS = ("below", "above", "opposite", *THREADS, *QUARTER_JUMPS, "next4", "prev4", "find1", "find3", "find4", "bench2")
OUTPUTS = ("item", "sign", "run")
INPUTS = ("q1", "q2", "q3", "q4", "any")
QUARTERS = 4
CLOCKS = ("letter", "word", "line")
RESETS = {"letter": ("word", "line"), "word": ("line",)}
DELTAS = {"next": 1, "prev": 3, "opp": 2}
DRIVES = ("place", "placeset", "gallowsplace", "len", "gallows")
PLACE_DRIVES = ("place", "placeset", "gallowsplace")
# A phase that settles: the first letter of a word on the first phase, every letter after it on the last (state_cuts.py).
TAIL = "tail"
MAX_PERIOD = 4
EDGE_N = 6
BY_THREAD = ("before", "after", "beforex", "afterx", "unit", "unitbefore", "unitafter")
WINDOWS = ("next2", "prev2", "around3")
BY_EDGE = tuple(f"{kind}{n}" for kind in ("first", "last", "dropfirst", "droplast") for n in range(1, EDGE_N + 1))
FIXED_CUTS = BY_THREAD + tuple(f"w{w}" for w in WINDOWS) + BY_EDGE
CUT_RULES = ("thread", "free") + FIXED_CUTS
SPAN_TAILS = ("next", "one", "item")
BEAKS = ("beak_v", "beak_sign")
SPANS = tuple(f"{way}_{tail}" for way in ("span", "arc") for tail in SPAN_TAILS) + BEAKS
SPAN_RINGS = (1, 3, 4)
SPAN_MAX = 10
SPAN_TAIL = NP
SPAN_CELLS_AT_ONCE = 4_000_000
A_FAMILY_TAILS = frozenset(("n", "r", "l", "m"))
AIMS = ("middle", "start", "end", "nearest")
POINTS = ("start", "middle", "end")
GALLOWS = ("k", "t", "f", "p")
MAX_STEPS = 3
GAPS = ("letter", "setting", "none")
MIN_LETTERS = 12
COST = {
    "below": 1,
    "above": 1,
    "opposite": 1,
    "thread1": 1,
    "thread2": 1,
    "thread3": 1,
    "thread4": 1,
    "thread0": 1,
    "ray0": 1,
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
    **{rule: 1 for rule in FIXED_CUTS},
    **{span: 1 for span in SPANS},
}
CUT_WORDS = {
    "before": "od začátku položky po niť včetně",
    "after": "od niti do konce položky",
    "beforex": "od začátku položky po niť, bez znaku pod nití",
    "afterx": "za nití do konce položky",
    "unit": "jednotka pod nití (rodina a celá)",
    "unitbefore": "od začátku položky do konce jednotky pod nití",
    "unitafter": "od začátku jednotky pod nití do konce položky",
    "wnext2": "znak pod nití a další",
    "wprev2": "předchozí a znak pod nití",
    "waround3": "předchozí, znak pod nití a další",
    **{f"first{n}": f"prvních {n} znaků" for n in range(1, EDGE_N + 1)},
    **{f"last{n}": f"posledních {n} znaků" for n in range(1, EDGE_N + 1)},
    **{f"dropfirst{n}": f"bez prvních {n} znaků" for n in range(1, EDGE_N + 1)},
    **{f"droplast{n}": f"bez posledních {n} znaků" for n in range(1, EDGE_N + 1)},
    "span_next": "běh mezi nití písmena a nití dalšího, poslední po niť prvního písmene dalšího slova",
    "span_one": "běh mezi nití písmena a nití dalšího, poslední jeden znak za nití",
    "span_item": "běh mezi nití písmena a nití dalšího, poslední od niti do konce položky",
    "arc_next": "oblouk mezi nití písmena a nití dalšího kratší cestou, poslední po niť prvního písmene dalšího slova",
    "arc_one": "oblouk mezi nití písmena a nití dalšího kratší cestou, poslední jeden znak za nití",
    "arc_item": "oblouk mezi nití písmena a nití dalšího kratší cestou, poslední od niti do konce položky",
    "beak_v": "běh od niti po směru hodin po nejbližší zobáček v téhož prstence (bez něj)",
    "beak_sign": "běh od niti po směru hodin po nejbližší v nebo číslovaný znak téhož prstence (bez něj)",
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
        return input_cost(self.input) + sum(COST[s] for s in self.steps) + COST[self.output]

    @property
    def choices(self) -> int:
        return 1 if self.input in COST and self.input != "any" else QUARTERS

    @property
    def walk(self) -> Walk | None:
        return None if self.input in COST else walk_named(self.input)

    def describe(self) -> str:
        words = {
            "below": "pod tím (prstenec dovnitř)",
            "above": "nad tím (prstenec ven)",
            "opposite": "naproti přes střed",
            "thread1": "niť rovnou na 1",
            "thread2": "niť rovnou na 2",
            "thread3": "niť rovnou na 3",
            "thread4": "niť rovnou na 4",
            "thread0": "niť rovnou na nápis středu podél oblouku",
            "ray0": "niť podél paprsku středu, nápis od středu ven",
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
        if self.walk is not None:
            start = f"znak písmena na 2, kvadrant po cestě {self.input}"
        elif self.input == "any":
            start = "znak písmena na 2, kvadrant volí písař"
        else:
            start = f"znak písmena na 2, kvadrant {self.input[1]}"
        end = {"item": "opiš položku", "sign": "opiš znak pod nití", "run": "opiš běh značek"}.get(
            self.output, f"opiš {CUT_WORDS.get(self.output, self.output)}"
        )
        return " → ".join([start] + [words[s] for s in self.steps] + [end])


@dataclass(frozen=True)
class Walk:
    """
    How the quarter of the row moves while the scribe writes. A register `phase` over the `path` of quarters: `clock`
    moves it by `step` (after a letter written, after a word, at a new line; None: it stands for the paragraph),
    `reset` puts it back on the first phase at the start of that unit, otherwise the paragraph starts on any phase (a
    free state of the reading). `drive`: the move is decided by what is written or by the letter (module `walks`).
    A letter that falls into a gap is left out and does not move it: the reader cannot see a letter that is not there.
    """

    name: str
    path: tuple[int, ...]
    clock: str | None
    step: int = 1
    reset: str | None = None
    drive: str | None = None

    @property
    def phases(self) -> int:
        return len(self.path)

    @property
    def free_start(self) -> bool:
        return self.reset is None

    @property
    def resync_after_slip(self) -> bool:
        """A word not read hides how many letters it had, so a clock of letters no longer knows its phase."""
        return self.clock == "letter" and self.reset != "word"

    @property
    def family(self) -> str:
        if self.drive:
            return "driven"
        if self.reset:
            return f"pattern from {self.reset} start, by {self.clock}"
        if self.clock is None:
            return "free per paragraph"
        return f"{'walk' if self.name.split('.')[0] in DELTAS else 'pattern'} by {self.clock}"

    def moved(self, phase: int, place: int, piece: tuple[str, ...]) -> int:
        """The phase after a letter is written (the plant's side of what the reading's program does)."""
        if self.drive is None:
            return (phase + self.step) % self.phases if self.clock == "letter" else phase
        if self.drive == TAIL:
            return self.phases - 1
        return (phase + drive_of(self.drive, place, piece)) % QUARTERS if self.drive != "placeset" else place % QUARTERS


GALLOWS_PLACES = frozenset((6, 8, 10))


def drive_of(drive: str, place: int, piece: tuple[str, ...]) -> int:
    """How far a driven walk moves after a letter: the row's place, the piece's length, a gallows in the piece."""
    if drive == "place":
        return place
    if drive == "gallowsplace":
        return int(place in GALLOWS_PLACES)
    if drive == "len":
        return len(piece)
    if drive == "gallows":
        return int(any(x in GALLOWS or x.strip("[]") in GALLOWS for x in piece))
    raise ValueError(f"no move for the drive {drive!r}")


def input_cost(name: str) -> int:
    """COST of a fixed input; a walk: a point for the register, one more for a reset; a driven walk two."""
    if name in COST:
        return COST[name]
    walk = walk_named(name)
    if walk.drive:
        return 2
    return 1 + (walk.reset is not None)


def primitive_paths(length: int) -> list[tuple[int, ...]]:
    """Every sequence of quarters of that length that is no shorter sequence repeated."""
    return [
        path
        for path in itertools.product(range(QUARTERS), repeat=length)
        if not any(length % d == 0 and path == path[:d] * (length // d) for d in range(1, length))
    ]


def cyclic_paths(length: int) -> list[tuple[int, ...]]:
    """primitive_paths up to where the cycle starts (a free start reads them all), the walks by +1, -1, +2 left out."""
    walks = {(0, 1, 2, 3), (0, 3, 2, 1), (0, 2), (1, 3)}
    return sorted({min(path[k:] + path[:k] for k in range(length)) for path in primitive_paths(length)} - walks)


def path_name(path: tuple[int, ...]) -> str:
    return "p" + "".join(str(q + 1) for q in path)


def walk_named(name: str) -> Walk:
    """The walk of a name: next.letter, para, p12.word, p1234.letter.word (reset at a word), place.driven."""
    parts = name.split(".")
    if name == "para":
        return Walk(name, (0, 1, 2, 3), None)
    if parts[1:] == ["driven"]:
        return Walk(name, (0, 1, 2, 3), "letter", drive=parts[0])
    if parts[0] in DELTAS:
        return Walk(name, (0, 1, 2, 3), parts[1], step=DELTAS[parts[0]])
    path = tuple(int(x) - 1 for x in parts[0][1:])
    return Walk(name, path, parts[1], reset=parts[2] if len(parts) > 2 else None)


def walks(max_period: int = MAX_PERIOD) -> list[Walk]:
    """
    Every way the quarter can move that can be listed (README, "Prostor stavů"):
      para                 any quarter per paragraph, standing still inside it (a clock of paragraphs with a free start)
      next, prev, opp      +1, -1, +2 by letter, word or line, from a free start per paragraph
      p..                  every fixed cycle of quarters up to max_period, by letter, word or line, from a free start
      p...letter.word and  every such sequence read from its first place at every word or line (the +1, -1, +2 walks
      p...letter.line,     with a counted starting quarter are among them)
      p...word.line
      *.driven             the move decided by the row's place, the place's being a gallows, the piece's length or a
                           gallows in the piece; an arbitrary function sign -> move cannot be listed (4^17, 4^25)
    """
    out = [walk_named("para")]
    out += [walk_named(f"{delta}.{clock}") for delta in DELTAS for clock in CLOCKS]
    lengths = range(2, max_period + 1)
    out += [walk_named(f"{path_name(p)}.{clock}") for n in lengths for p in cyclic_paths(n) for clock in CLOCKS]
    for clock, resets in RESETS.items():
        for reset in resets:
            out += [walk_named(f"{path_name(p)}.{clock}.{reset}") for n in lengths for p in primitive_paths(n)]
    out += [walk_named(f"{drive}.driven") for drive in DRIVES]
    return out


def walk_counts(max_period: int) -> dict[str, int]:
    """How many walks each family has, without listing them: where the space runs away."""
    walk_paths = 2 * (max_period >= 2) + 2 * (max_period >= 4)
    cyclic = sum(primitive_count(n) // n for n in range(2, max_period + 1)) - walk_paths
    primitive = sum(primitive_count(n) for n in range(2, max_period + 1))
    return {
        "free per paragraph": 1,
        "walk +1, -1, +2": len(DELTAS) * len(CLOCKS),
        "cycle from a free start": cyclic * len(CLOCKS),
        "sequence from the start of a word or line": primitive * 3,
        "driven": len(DRIVES),
    }


def primitive_count(n: int) -> int:
    """Sequences of quarters of length n that are no shorter sequence repeated (Moebius over the divisors)."""
    return sum(moebius(d) * QUARTERS ** (n // d) for d in range(1, n + 1) if n % d == 0)


def moebius(n: int) -> int:
    primes = [p for p in range(2, n + 1) if n % p == 0 and all(p % f for f in range(2, math.isqrt(p) + 1))]
    return 0 if any(n % (p * p) == 0 for p in primes) else (-1) ** len(primes)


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


def goes_through_another_ring(steps: tuple[str, ...]) -> bool:
    """
    Rule P-A (docs/smer.md; RemoteFox 3 Nov 2026: "najdi na prstenci 2 písmeno, jdi o krok vedle ... je jen posunutá
    voynichština vstupu"): between input and output at least one step off the row.
    """
    ring = ROW_RING
    for step in steps:
        if step in THREADS or step in CENTRE_STEPS or step.startswith("find"):
            ring = int(step[-1])
        elif step == "below":
            ring += 1
        elif step == "above":
            ring -= 1
        if ring != ROW_RING:
            return True
    return False


def finds_the_same_sign(steps: tuple[str, ...]) -> bool:
    """Rule P-B (docs/smer.md), only marked: `find` on a ring, which has not all 17 signs of the row (I236)."""
    return any(step.startswith("find") for step in steps)


def programs(max_steps: int = MAX_STEPS, on_the_row: bool = False, outputs: tuple[str, ...] = OUTPUTS) -> list[Program]:
    """
    Every program of 1 to max_steps steps that is well formed (bench2 only last) and obeys P-A, cheapest first.
    on_the_row: also those that never leave the row, to count them. outputs: OUTPUTS, or the fixed cuts as outputs.
    """
    out = []
    for n in range(1, max_steps + 1):
        for steps in itertools.product(STEPS, repeat=n):
            if "bench2" in steps[:-1]:
                continue
            if not on_the_row and not goes_through_another_ring(steps):
                continue
            for inp in INPUTS:
                for output in outputs:
                    out.append(Program(inp, steps, output))
    return sorted(out, key=lambda p: (p.cost, len(p.steps), p.name))


class Wheel:
    """
    The wheel as arrays by angle (box.wheel.angle_rings, built once, shared), the shift of every ring against every
    other under every setting (cells), the universe of pieces the programs write (ids). aim: where the scribe lays the
    thread on the row's sign: its `middle` (the first version), `start` or `end`, or `nearest`: the middle, and where
    that falls into a gap the nearest item of the ring instead of giving up (RemoteFox 3 Nov 2026: a human would not
    drop half the programs for where a thread happens to fall). positions: other settings than settings() (anything with
    `rotation` and `describe`; two_turns.py), the universe of pieces stays the same. points: the point of the thread
    inside the row's sign as the scribe's choice at every letter (POINTS, the module's "Point"); None the aim's one.
    rings: another wheel by angle than the drawn one (angle_rings.dealt, the null of a dealt wheel); None the drawn.
    centre: the inscriptions of the centre as two more rings (angle_rings.centre: the arcs, ring 0, and the rays, ring
    6), the outputs of the steps thread0 and ray0; they turn with the innermost disc (CENTRE_TURN_AS). Without it the
    wheel, its universe and its books are what they were.

    Raises:
        ValueError: An unknown aim or point, a point given twice, or points with the aim start or end (the aim then
            is the point).
    """

    def __init__(
        self,
        aim: str = "middle",
        fixed_cuts: bool = False,
        positions: tuple | None = None,
        points: tuple[str, ...] | None = None,
        rings: dict[int, angle_rings.Ring] | None = None,
        centre: bool = False,
    ) -> None:
        if aim not in AIMS:
            raise ValueError(f"aim is one of {AIMS}, not {aim!r}")
        if points is not None:
            if not points or any(p not in POINTS for p in points) or len(set(points)) < len(points):
                raise ValueError(f"points are distinct ones of {POINTS}, not {points!r}")
            if aim in ("start", "end"):
                raise ValueError(f"with points the aim is middle or nearest, not {aim!r}: the point is chosen per letter")
        self.aim = aim
        self.points = points
        self.settings = settings() if positions is None else positions
        self.rings = angle_rings.load() if rings is None else rings
        self.centre = centre
        if centre:
            self.rings = {**self.rings, **angle_rings.centre()}
        self.row = list(self.rings[ROW_RING].texts[:QUARTER])
        self.universe: dict[tuple[str, ...], int] = {}
        self.shift = shifts_of(self.settings)
        if centre:
            self.shift = self.shift[:, CENTRE_TURN_AS][:, :, CENTRE_TURN_AS]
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
        self.row_cells = row_cells_of(self.rings[ROW_RING], aim)
        self.point_cells = (
            self.row_cells[None, :]
            if points is None
            else np.stack([row_cells_of(self.rings[ROW_RING], p) for p in points])
        )
        self.nearest = {k: nearest_by_cell(r) for k, r in self.rings.items()} if aim == "nearest" else None
        self.occurrences = {k: self.sign_places(k) for k in (1, 3, 4)}
        self.item_middle = {
            k: np.array([m[len(m) // 2] for m in r.middles], dtype=np.int64) for k, r in self.rings.items()
        }
        self.cut_tables: dict[str, dict] = {}
        self.spans: dict[int, SpanRing] = {}
        if fixed_cuts:
            self.add_cuts(FIXED_CUTS)

    @property
    def n_points(self) -> int:
        return len(self.point_cells)

    def choices(self, program: Program) -> int:
        """The choices of a letter in the program's code book: its quarters times the points."""
        return program.choices * self.n_points

    def require_one_point(self, user: str) -> None:
        """
        For code that reads the choices of a book as quarters (wheel_rules, ei_step): the thread on one point only.

        Raises:
            ValueError: A wheel with the point as a choice.
        """
        if self.n_points != 1:
            raise ValueError(
                f"{user} reads the choices of a book as quarters; a wheel with {self.n_points} points of the thread "
                f"({', '.join(self.points)}) would make it count the points as quarters: build it without points"
            )

    def add_spans(self) -> None:
        """Every run of 1 to SPAN_MAX signs of rings 1, 3, 4 clockwise as pieces of the universe; before Universe.of."""
        for k in SPAN_RINGS:
            if k not in self.spans:
                self.spans[k] = SpanRing.of(self, k)

    def add_cuts(self, rules: tuple[str, ...] = CUT_RULES) -> None:
        """Every run of signs of every item and joined run as pieces of the universe; call before Universe.of."""
        for rule in rules:
            if rule not in self.cut_tables:
                self.cut_tables[rule] = {k: self.cuts_of_ring(k, rule) for k in self.rings}

    def cuts_of_ring(self, ring: int, rule: str) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
        """[items, the sign under the thread, cuts] and the same over the joined runs, and where an item starts in its run."""
        r = self.rings[ring]
        items = self.table_of_cuts(r.signs, rule)
        runs = self.table_of_cuts(r.run_signs, rule) if len(r.run_signs) else np.full((0, 1, 1), -1, dtype=np.int64)
        offset = np.zeros(len(r.signs), dtype=np.int64)
        for k in range(len(r.run_signs)):
            at = 0
            for p in np.flatnonzero(r.run == k).tolist():
                offset[p] = at
                at += len(r.signs[p])
        return items, runs, offset

    def table_of_cuts(self, sequences, rule: str) -> np.ndarray:
        rows = [[[self.piece(c) for c in cuts_at(seq, s, rule)] for s in range(len(seq))] for seq in sequences]
        width = max(len(seq) for seq in sequences)
        cuts = max(len(cell) for row in rows for cell in row)
        table = np.full((len(rows), width, cuts), -1, dtype=np.int64)
        for k, row in enumerate(rows):
            for s, cell in enumerate(row):
                table[k, s, : len(cell)] = cell
        return table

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


@dataclass(frozen=True)
class SpanRing:
    """
    A ring's signs in clockwise order (by their drawn middles, across items and gaps) and the piece id of the run of
    every length 1..SPAN_MAX from every sign (ids[i, n], column 0 unused); `item_rest[i]` how many signs from i to the
    end of its item; `stop[beak][i]` how many signs from i clockwise before the nearest stopper of the ring (BEAKS).
    """

    middles: np.ndarray
    signs: tuple[str, ...]
    ids: np.ndarray
    item_rest: np.ndarray
    stop: dict[str, np.ndarray]

    @classmethod
    def of(cls, wheel: Wheel, ring: int) -> SpanRing:
        r = wheel.rings[ring]
        order = sorted((m, p, i) for p, mids in enumerate(r.middles) for i, m in enumerate(mids))
        middles = np.array([m for m, _, _ in order], dtype=np.int64)
        signs = tuple(r.signs[p][i] for _, p, i in order)
        n = len(signs)
        ids = np.full((n, SPAN_MAX + 1), -1, dtype=np.int64)
        for i in range(n):
            for length in range(1, SPAN_MAX + 1):
                ids[i, length] = wheel.piece(tuple(signs[(i + j) % n] for j in range(length)))
        item_rest = np.array([len(r.signs[p]) - i for _, p, i in order], dtype=np.int64)
        stoppers = {"beak_v": lambda s: s == "v", "beak_sign": lambda s: s == "v" or s.startswith("@")}
        stop = {beak: signs_before_stop(signs, stoppers[beak]) for beak in BEAKS}
        return cls(middles, signs, ids, item_rest, stop)

    def rank(self, cells: np.ndarray) -> np.ndarray:
        """Per thread cell the index of the first sign at or after it clockwise (its middle not before the cell)."""
        return np.searchsorted(self.middles, np.asarray(cells) % angle_rings.CELLS, side="left")

    def lengths(self, ranks_from: np.ndarray, ranks_to: np.ndarray) -> np.ndarray:
        """The signs whose middle lies in [thread from, thread to) clockwise; 0 when the two threads coincide."""
        return (ranks_to - ranks_from) % len(self.signs)


def signs_before_stop(signs: tuple[str, ...], is_stop) -> np.ndarray:
    """Per sign of a ring how many signs from it clockwise come before the nearest stopper (0 on a stopper itself)."""
    n = len(signs)
    stops = [i for i, s in enumerate(signs) if is_stop(s)]
    if not stops:
        raise ValueError("a ring without a stopper")
    return np.array([min((j - i) % n for j in stops) for i in range(n)], dtype=np.int64)


def shifts_of(positions: tuple) -> np.ndarray:
    """
    [settings, 5, 5] cells ring k is turned against ring j: the turn of every pair of discs rounded once, a disc's turn
    the sum of the pairs outside it, so a thread across rings adds up exactly (a thread from ring 2 to 1 and on to 4 lands
    where one from 2 to 4 does) and a turn moves only the rings it turns. With one turned disc this is the rounding of
    that one turn, as before.
    """
    scale = angle_rings.CELLS / 360
    out = np.zeros((len(positions), 5, 5), dtype=np.int64)
    for s, position in enumerate(positions):
        rotation = position.rotation
        discs = np.cumsum([0] + [round(turn * scale) for turn in rotation.turns])
        groups = geo.ring_groups(rotation.layout)
        turn = np.array([0] + [discs[geo.disc_of(groups, ring)] for ring in range(1, 5)], dtype=np.int64)
        out[s] = turn[:, None] - turn[None, :]
    return out


@dataclass
class Position:
    """
    Every (setting, letter, choice) at once: ring, cell on it, item hit (-1 gap), sign index (-1 none), bench, alive,
    and the point of the thread in the row's sign (an index of Wheel.point_cells).
    """

    setting: np.ndarray
    letter: np.ndarray
    ring: np.ndarray
    cell: np.ndarray
    item: np.ndarray
    sign: np.ndarray
    bench: np.ndarray
    alive: np.ndarray
    point: np.ndarray

    def copy(self) -> Position:
        return Position(*(getattr(self, f).copy() for f in self.__dataclass_fields__))


def start(wheel: Wheel, inp: str) -> Position:
    """The thread on the letter's sign of the row: per (setting, letter, quarter, point), the point fastest."""
    quarters = np.arange(4) if inp == "any" else np.array([int(inp[1]) - 1])
    grid = np.meshgrid(np.arange(len(wheel.settings)), np.arange(NP), quarters, np.arange(wheel.n_points), indexing="ij")
    s, letter, q, point = (x.reshape(-1) for x in grid)
    place = letter + QUARTER * q
    n = len(s)
    return Position(
        s,
        letter,
        np.full(n, ROW_RING),
        wheel.point_cells[point, place],
        place,
        np.zeros(n, np.int64),
        np.full(n, -1),
        np.ones(n, dtype=bool),
        point,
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
    if step in CENTRE_STEPS:
        if not wheel.centre:
            raise ValueError(f"{step}: a wheel without the centre (Wheel(centre=True))")
        target = CENTRE_STEPS[step]
        out.alive &= pos.ring != target
        for ring in np.unique(pos.ring[out.alive]).tolist():
            m = out.alive & (pos.ring == ring)
            cross(wheel, out, m, target, pos.cell[m] - wheel.shift[pos.setting[m], target, ring])
        return out
    if step in QUARTER_JUMPS:
        # A thread that fell between the signs of the row (after `opposite`) stands on no sign: nothing to jump from.
        on_sign = (pos.ring == ROW_RING) & (pos.item >= 0)
        m = pos.alive & on_sign
        out.alive &= on_sign
        place = (pos.item[m] + QUARTER_JUMPS[step]) % PLACES
        out.item[m] = place
        out.sign[m] = 0
        out.cell[m] = wheel.point_cells[pos.point[m], place]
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


def cuts_at(signs: tuple[str, ...], at: int, rule: str) -> list[tuple[str, ...]]:
    """
    What the scribe may copy of an item with the thread through its sign `at`: `thread` every run of signs through it
    (whole first), `free` every run of the item, `before` up to and with it, `after` from it on (RemoteFox 3 Nov 2026:
    "uřízneš nití qo- nebo qok- z qokaru"). Signs are the measured glyphs, so a cut may fall inside the a family.
    """
    n = len(signs)
    if rule in FIXED_CUTS:
        piece = fixed_cut(signs, at, rule)
        return [piece] if piece else []
    if rule == "thread":
        spans = [(a, b) for a in range(at + 1) for b in range(at + 1, n + 1)]
    elif rule == "free":
        spans = [(a, b) for a in range(n) for b in range(a + 1, n + 1)]
    else:
        raise ValueError(f"cut rule is one of {CUT_RULES}, not {rule!r}")
    return [signs[a:b] for a, b in sorted(spans, key=lambda ab: (ab[0] - ab[1], ab[0]))]


def fixed_cut(signs: tuple[str, ...], at: int, rule: str) -> tuple[str, ...]:
    """
    One cut the scribe makes the same way every time (RemoteFox 3 Nov 2026: "souhlasím že bysme měli používat pevný řez,
    akorát nevím který"), empty where it leaves nothing. By the thread: where it falls decides the length, so one rule
    copies almost a whole item once and one sign another time. Windows: a fixed length around the thread. By the edge: a
    fixed length from the item's start or end (shorter items whole), or the item without it.
    """
    n = len(signs)
    if rule == "before":
        return signs[: at + 1]
    if rule == "after":
        return signs[at:]
    if rule == "beforex":
        return signs[:at]
    if rule == "afterx":
        return signs[at + 1 :]
    if rule.startswith("unit"):
        a, b = next((a, b) for a, b in item_units(signs) if a <= at < b)
        return {"unit": signs[a:b], "unitbefore": signs[:b], "unitafter": signs[a:]}[rule]
    if rule == "wnext2":
        return signs[at : at + 2]
    if rule == "wprev2":
        return signs[max(0, at - 1) : at + 1]
    if rule == "waround3":
        return signs[max(0, at - 1) : at + 2]
    for kind in ("dropfirst", "droplast", "first", "last"):
        if rule.startswith(kind):
            k = int(rule[len(kind) :])
            return {
                "first": signs[:k],
                "last": signs[max(0, n - k) :],
                "dropfirst": signs[k:],
                "droplast": signs[: max(0, n - k)],
            }[kind]
    raise ValueError(f"cut rule is one of {CUT_RULES}, not {rule!r}")


def item_units(signs: tuple[str, ...]) -> list[tuple[int, int]]:
    """The units of an item as the canon spells words (rule 2): the a family (a, its i, one of n r l m) one unit."""
    out, at = [], 0
    while at < len(signs):
        end = at + 1
        if signs[at] == "a":
            while end < len(signs) and signs[end] == "i":
                end += 1
            if end < len(signs) and signs[end] in A_FAMILY_TAILS:
                end += 1
        out.append((at, end))
        at = end
    return out


def sign_under_thread(wheel: Wheel, pos: Position, m: np.ndarray, ring: int) -> np.ndarray:
    """The sign the thread passes through; between two signs of the item the one whose middle is nearer."""
    signs = pos.sign[m].copy()
    middles = wheel.rings[ring].middles
    for k in np.flatnonzero(signs < 0).tolist():
        options = np.array(middles[pos.item[m][k]], dtype=np.int64)
        signs[k] = int(np.argmin(circular(options - pos.cell[m][k])))
    return signs


def circular(cells: np.ndarray) -> np.ndarray:
    """The distance of cell differences around the ring."""
    half = angle_rings.CELLS // 2
    return np.abs((cells + half) % angle_rings.CELLS - half)


def row_cells_of(row: angle_rings.Ring, aim: str) -> np.ndarray:
    """Where the thread lies on each place of the row: the sign's middle, or the first or last cell of its arc."""
    if aim not in ("start", "end"):
        return np.array([row.middles[p][0] for p in range(PLACES)], dtype=np.int64)
    cells = []
    for p in range(PLACES):
        arc = np.flatnonzero(row.item == p)
        middle = row.middles[p][0]
        offsets = circular(arc - middle) * np.sign(
            (arc - middle + angle_rings.CELLS // 2) % angle_rings.CELLS - angle_rings.CELLS // 2
        )
        cells.append(int(arc[np.argmin(offsets) if aim == "start" else np.argmax(offsets)]))
    return np.array(cells, dtype=np.int64)


def nearest_by_cell(ring: angle_rings.Ring) -> np.ndarray:
    """Per cell the cell of the nearest item: itself on an item, otherwise the closest edge around the ring."""
    on = np.flatnonzero(ring.item >= 0)
    distance = circular(np.arange(angle_rings.CELLS)[:, None] - on[None, :])
    return on[np.argmin(distance, axis=1)]


def cross(wheel: Wheel, out: Position, m: np.ndarray, ring: int, cells: np.ndarray) -> None:
    """The thread at `cells` of `ring` for the elements m: the item it crosses (-1 a gap) and the sign it passes."""
    cells = cells % angle_rings.CELLS
    if wheel.nearest is not None:
        cells = wheel.nearest[ring][cells]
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
        inp = inp if inp in COST else "any"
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
        that letter cannot be written under that setting, a setting with fewer than MIN_LETTERS letters is no setting;
        "none": a setting stands while it writes any letter (what a program can write at all, beak_coverage.py).

        Raises:
            ValueError: An unknown gap rule.
        """
        if gap not in GAPS:
            raise ValueError(f"gap is one of {GAPS}, not {gap!r}")
        if program.output in FIXED_CUTS:
            if program.output not in self.wheel.cut_tables:
                raise ValueError(
                    f"the wheel has no table of the cut {program.output!r}: Wheel.add_cuts before Universe.of"
                )
            return self.cut_book(Program(program.input, program.steps, "item"), program.output, gap)
        ids = finish(self.wheel, self.position(program.input, program.steps), program.output)
        book = ids.reshape(len(self.wheel.settings), NP, self.wheel.choices(program))
        return with_gap_rule(book, gap, program.walk is not None)

    def cut_book(self, program: Program, rule: str, gap: str = "letter") -> np.ndarray:
        """
        As codebook, with every cut the rule allows of the item hit: [settings, 17, choices x cuts], whole item first,
        -1 pads. `run`: cuts of the joined run; `item` and `sign` are one such book. A bench stays what it is.
        """
        return self.cut_book_at(self.position(program.input, program.steps), program, rule, gap)

    def cut_book_at(self, pos: Position, program: Program, rule: str, gap: str = "letter") -> np.ndarray:
        """cut_book from the position after the program's steps (computed once for many rules)."""
        tables = self.wheel.cut_tables[rule]
        width = max(max(t[0].shape[2], t[1].shape[2]) for t in tables.values())
        cells = np.full((len(pos.ring), width), -1, dtype=np.int64)
        hit = pos.alive & (pos.item >= 0)
        for ring in np.unique(pos.ring[hit]).tolist():
            m = np.flatnonzero(hit & (pos.ring == ring))
            items, runs, offset = tables[ring]
            at = sign_under_thread(self.wheel, pos, hit & (pos.ring == ring), ring)
            place = pos.item[m]
            run = self.wheel.rings[ring].run[place]
            joined = (program.output == "run") & (run >= 0)
            cells[m[~joined], : items.shape[2]] = items[place[~joined], at[~joined]]
            if joined.any():
                cells[m[joined], : runs.shape[2]] = runs[run[joined], at[joined] + offset[place[joined]]]
        whole = finish(self.wheel, pos, "item" if program.output == "sign" else program.output)
        bench = pos.alive & (pos.item < 0) & (whole >= 0)
        cells[bench, 0] = whole[bench]
        used = int(np.max(np.count_nonzero(cells >= 0, axis=1), initial=1))
        book = cells[:, :used].reshape(len(self.wheel.settings), NP, self.wheel.choices(program) * used)
        return with_gap_rule(book, gap, program.walk is not None)

    def span_book(self, program: Program, gap: str = "letter") -> np.ndarray:
        """
        [settings, 17 x C, 17 x C + 1] piece ids of a span program (SPANS), C = Wheel.choices(program) the copies of a
        letter's thread (its quarters with `any`, times the points of the thread): row x x C + c the thread of letter x
        laid on its copy c, column y x C + c' the run from that thread to the thread of y on its copy c' on the ring the
        steps end on (`arc_*`: from whichever of the two threads is first on the shorter arc; the same thread twice, a
        doubled letter on the same copy, copies the one sign after it), the last column the last letter's tail
        (`*_one`, `*_item`; `*_next` has none, its last letter takes the column of the next word's first letter;
        `beak_*`: every column the run from the letter's thread to the nearest stopper). -1 where the run is empty,
        longer than SPAN_MAX, or a thread is dead or still on the row. One fixed quarter without points is C = 1: the
        book [settings, 17, 17 + 1] with the tail in column SPAN_TAIL. The copy the next letter is written from is the
        reader's state (spans.chain_paths). A walk is no span program.

        Raises:
            ValueError: Not a span program, a walk, or a wheel without add_spans.
        """
        if program.output not in SPANS:
            raise ValueError(f"{program.name}: the output is not one of {SPANS}")
        if program.walk is not None:
            raise ValueError(f"{program.name}: a span book has no walk; its copies are its state")
        if not self.wheel.spans:
            raise ValueError("the wheel has no spans: Wheel.add_spans before Universe.of")

        pos = self.position(program.input, program.steps)
        rows = NP * self.wheel.choices(program)
        shape = (len(self.wheel.settings), rows)
        ring, cell, alive = (getattr(pos, f).reshape(shape) for f in ("ring", "cell", "alive"))
        book = np.full((*shape, rows + 1), -1, dtype=np.int64)
        chunk = max(1, SPAN_CELLS_AT_ONCE // (rows * rows))
        for a in range(0, shape[0], chunk):
            b = a + chunk
            fill_spans(self.wheel, program.output, book[a:b], ring[a:b], cell[a:b], alive[a:b])
        with_gap_rule(book.reshape(shape[0], NP, -1), gap, False)
        return book

    def ring_span_book(self, programs: tuple[Program, ...], gap: str = "letter") -> np.ndarray:
        """
        The output ring chosen per piece (Fable 7 Nov 2026; f66r 1/4: `qok` from ring 1, `eeody` from ring 4): the span
        books of programs that differ in the ring their steps end on, side by side, [settings, R, len(programs) x (R +
        1)] with R the rows of one book; block r is programs[r]'s book. The rule of the gap holds over all rings. Which
        ring a piece may take is the reader's rule (spans.RING_RULES).

        Raises:
            ValueError: Programs whose books have not the same rows (another input or another wheel).
        """
        books = [self.span_book(program, "none") for program in programs]
        if len({b.shape for b in books}) != 1:
            raise ValueError(f"{[p.name for p in programs]}: span books of different shapes {[b.shape for b in books]}")
        book = np.concatenate(books, axis=2)
        with_gap_rule(book.reshape(book.shape[0], NP, -1), gap, False)
        return book


def fill_spans(wheel: Wheel, output: str, book: np.ndarray, ring: np.ndarray, cell: np.ndarray, alive: np.ndarray) -> None:
    """Composer.span_book over a slice of the settings: book [settings, R, R + 1], ring / cell / alive [settings, R]."""
    rows = ring.shape[1]
    for k in np.unique(ring[alive]).tolist():
        if k not in wheel.spans:
            continue
        span = wheel.spans[k]
        here = alive & (ring == k)
        rank = span.rank(cell)
        first = rank % len(span.signs)
        if output in BEAKS:
            ahead = span.stop[output][first]
            ok = here & (ahead >= 1) & (ahead <= SPAN_MAX)
            book[ok] = span.ids[first[ok], ahead[ok]][:, None]
            continue
        length = span.lengths(rank[:, :, None], rank[:, None, :])
        start = np.broadcast_to(first[:, :, None], length.shape).copy()
        if output.startswith("arc_"):
            back = (cell[:, None, :] - cell[:, :, None]) % angle_rings.CELLS > angle_rings.CELLS // 2
            length = np.where(back, span.lengths(rank[:, None, :], rank[:, :, None]), length)
            start = np.where(back, np.broadcast_to(first[:, None, :], length.shape), start)
            length[:, np.arange(rows), np.arange(rows)] = 1
        ok = here[:, :, None] & here[:, None, :] & (length >= 1) & (length <= SPAN_MAX)
        book[:, :, :rows][ok] = span.ids[start[ok], length[ok]]
        if output.endswith("_next"):
            continue
        tail = np.ones_like(first) if output.endswith("_one") else span.item_rest[first]
        book[:, :, rows][here] = span.ids[first[here], np.minimum(tail[here], SPAN_MAX)]


def packed_cells(book: np.ndarray) -> np.ndarray:
    """
    A book whose columns mean something (a span book's next letter) as a book of cuts for the reading machine: per cell
    its different pieces packed to the left, -1 after them (reading.read(..., packed=True)).
    """
    width = max(1, int(max((len(set(row.tolist()) - {-1}) for row in book.reshape(-1, book.shape[2])), default=1)))
    out = np.full((*book.shape[:2], width), -1, dtype=np.int64)
    for s, letter in zip(*np.nonzero((book >= 0).any(2))):
        pieces = sorted(set(book[s, letter].tolist()) - {-1})
        out[s, letter, : len(pieces)] = pieces
    return out


def with_gap_rule(book: np.ndarray, gap: str, walking: bool) -> np.ndarray:
    """
    The rule of the gap over a code book. Strict and walking, a setting needs every letter in every quarter, because the
    walk takes each of them there; the choices of `any` need one.
    """
    written = book >= 0
    writable = (
        written.reshape(*book.shape[:2], QUARTERS, -1).any(3).all(2) if walking and gap == "setting" else written.any(2)
    ).sum(1)
    book[writable < {"setting": NP, "letter": MIN_LETTERS, "none": 1}[gap]] = -1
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
