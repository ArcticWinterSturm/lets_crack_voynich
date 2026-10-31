"""
Are the small changes between neighbouring similar words of a line steps on the wheel of f57v, more than chance
gives? (RemoteFox 26 Oct 2026, 11:50: "qo- shedy, qokey qoked okees ... very artificial words ... qokeey qokey
qokeed okedy ... the cleartext reuses the output of the words in the ciphertext and picks pieces of words grouped
somewhere, or it turns little".) Known before: the same word twice in a row 0.014 (languages <= 0.006), a repeat in
the line 0.055 (<= 0.048), data/core_vocabulary_run.txt.

Question  Every two neighbouring words of a line whose edit distance in units of the wheel's alphabet is 1 or 2
          (every reading per occurrence; the pair takes the readings and the alignment with the fewest edits and,
          among those, the most named steps). Every edit is one of
            N  neighbour: a unit replaced by the unit of a neighbouring mark: two marks next to each other on one
               ring (the facing units, last of the one and first of the next; ring 2 is the row of seventeen, so
               neighbouring places of the row are in), or the two units of a two-unit mark (vs, yf, vo, @169;v);
            O  opposite: a unit replaced by the unit of a mark opposite it on the same ring (180 degrees within
               180 / items of the ring, half the mean arc of an item: ring 1 3.5, ring 2 2.6, ring 3 5.8, ring 4 5.1
               degrees; on ring 2 only f <-> p, place 9 of quarters 1-2 against 3-4);
            E  e +-1: an e put in or left out next to an e or a gallows (k t p f): the count of e in the core +-1
               (qokeey -> qokey, qokey -> qoky);
            G  gallows: one of k t p f replaced by another (k place 7 of the row, f/p 9, t 11);
            X  any other small change.
          N and O are the geometry of the wheel; E and G are named steps that do not depend on where items stand.
Measure   geo = (N + O) / edits over the near pairs of a text; beside it step = (N + O + E + G) / edits, the share
          of every class, the share of near pairs among neighbouring pairs and of repeats (distance 0, no edit).
Nulls     (a) the wheel with its items dealt anew among the places (rings 1, 3, 4 each permuted; ring 2 one
              permutation of the seventeen places applied to all four copies, so the row stays four copies of one
              row), 20 draws: the same pairs, the same code, z of geo. Breaks the geometry, keeps the stock. E and G
              do not move under it.
          (b) the words dealt anew inside every page (as box.control's null "words in page"), 20 draws: the
              neighbourhood, or the page's vocabulary? z of the near share and of the class shares.
          (c) Timm's self-citation (Timm 2014, Timm and Schinner 2020; as the project's self_citation.py has it,
              there was no network to check their text): the second word of every near pair is the first one
              copied with the same number of arbitrary small edits, substitute, put in or leave out (a third
              each) at a uniform place, the unit uniform over the letter units of the wheel (not the manuscript's
              frequencies), 20 draws; z of the class shares.
Control   box.control: the plant is Latin under plant W on the lines of hand 2 (seam start phi 0.5, 4 % local
          errors) with a frame unit in front of every word that walks one step on the wheel per word (a random N
          or O neighbour of the frame before; a line starts anywhere), so a repeated plain word gives nearly the
          same cipher word. Negative "timm": the same, the frame drawn anew at random every word (as many small
          changes, random). Also plant W without frame (substitution), the box's noise, the plant's words dealt
          across the text. The rule, the prediction and the named hypotheses are registered before anything is
          measured.
Named     (controller and RemoteFox, 26 Oct 2026, from the drawing; registered as rules of their own)
          H-opposite: in neighbouring pairs that differ only in the count of e in the core, the best source items of
            the two words stand opposite each other on one ring (okeey item 37 at 205.8 degrees, okey item 12 at
            24.3, ring 1). Source items of a word: the items (kind word, rings 1 to 4) with the longest common run
            of units touching the word's core (the gallows with their e, else the first run of e), at least 3
            units, every tie kept; per pair the share of source pairs (a, b) standing opposite (ties split
            evenly), averaged over the pairs. Null: the items dealt among the places, 200 draws. Control at the level of the
            source items (synthetic, not a text): half the pairs given the item opposite.
          H-qo-sector: the source item of a qo- word (q left out, the item qokar excluded) stands in the quarter of
            the row where qokar stands, more often than that of an o- word: diff = share(qo) - share(o). The same
            null and a synthetic control (half the qo- words given an item of that quarter).
          Post hoc, outside every rule: the ring 1 items with ok or q, two opposite clusters? The axial
            concentration (resultant of the doubled angles) against ring 1 permuted.
Merges    nothing: canon units (box.sources.CANON), r and s apart (rs_hook rows beside), k and t apart, f and p
          apart.
Reading   box.sources: his reading where he read the page, ZL elsewhere; hands 1, 2, 3 (the first 10 000 tokens,
          layer noise, every reading per occurrence) and the text of f66r; the plant's book through
          control.hands() (MDL reading per type).

Run from data/:
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/lavice/neighbour_wheel_steps.py > neighbour_wheel_steps_run.txt
"""

from __future__ import annotations

import sys
import math
import time
import random
import itertools
import statistics
from dataclasses import dataclass
from functools import cached_property

from box import result
from box import control
from box import sources

COST = "heavy"
NAME = "neighbour_wheel_steps"
SEED = 2610
HANDS = ("1", "2", "3")
SIZE = 10000
NULL_WHEELS = 20
SIDE_DRAWS = 20
ITEM_DRAWS = 200
SYNTHETIC_DRAWS = 10
STRIDE = 5
NEAR = 2
SOURCE_RUN = 3
GALLOWS = frozenset("ktpf")
E_CONTEXT = GALLOWS | {"e"}
CLASSES = ("N", "O", "E", "G", "X")
GEOMETRIC = frozenset("NO")
QUARTERS = sources.wheel.geometry().quarters
EXAMPLE_LINE = "f76r.3"

Readings = tuple[tuple[str, ...], ...]
ItemId = tuple[int, int]


def letter(unit: str) -> bool:
    return not "" <= unit[0] <= ""


def expand(units) -> list[tuple[str, ...]]:
    return [tuple(g for part in combo for g in part) for combo in itertools.product(*units)]


ITEMS = sources.wheel.rings()
MIDS = {ring: [item.middle for item in items] for ring, items in ITEMS.items()}
READINGS = {(ring, item.place): expand(item.units) for ring, items in ITEMS.items() for item in items}
TOLERANCE = {ring: 180 / len(items) for ring, items in ITEMS.items()}
QOKAR = next((1, item.place) for item in ITEMS[1] if item.text == "qokar")
LETTERS = sorted({u for readings in READINGS.values() for r in readings for u in r if letter(u)})


def clockwise(a: float, b: float) -> float:
    d = (b - a) % 360
    return d - 360 if d > 180 else d


def quarter(angle: float) -> int:
    return min(range(len(QUARTERS)), key=lambda i: (angle - QUARTERS[i]) % 360)


class Wheel:
    """The items of every ring on its places: order[ring][j] is the item standing at place j (identity = f57v)."""

    def __init__(self, order: dict[int, list[int]]) -> None:
        self.order = order
        self.where = {ring: {item: j for j, item in enumerate(seq)} for ring, seq in order.items()}

    @classmethod
    def real(cls) -> Wheel:
        return cls({ring: list(range(len(items))) for ring, items in ITEMS.items()})

    @classmethod
    def shuffled(cls, rng: random.Random) -> Wheel:
        order = {}
        for ring, items in ITEMS.items():
            if ring == sources.wheel.ROW_RING:
                places = sources.wheel.ROW_PLACES
                perm = rng.sample(range(places), places)
                order[ring] = [q * places + perm[j] for q in range(len(items) // places) for j in range(places)]
            else:
                order[ring] = rng.sample(range(len(items)), len(items))
        return cls(order)

    def mid(self, item: ItemId) -> float:
        ring, place = item
        return MIDS[ring][self.where[ring][place]]

    def opposite_items(self, a: ItemId, b: ItemId) -> bool:
        return a != b and a[0] == b[0] and abs(abs(clockwise(self.mid(a), self.mid(b))) - 180) <= TOLERANCE[a[0]]

    @cached_property
    def neighbours(self) -> frozenset[tuple[str, str]]:
        pairs = set()
        for ring, seq in self.order.items():
            items = ITEMS[ring]
            for j, here in enumerate(seq):
                a, b = items[here], items[seq[(j + 1) % len(seq)]]
                if a.kind != "word" and b.kind != "word":
                    pairs |= {(x[-1], y[0]) for x in READINGS[(ring, a.place)] for y in READINGS[(ring, b.place)]}
                if a.kind != "word" and len(a.units) == 2:
                    pairs |= {(r[0], r[1]) for r in READINGS[(ring, a.place)] if len(r) == 2}
        return symmetric(pairs)

    @cached_property
    def opposite(self) -> frozenset[tuple[str, str]]:
        pairs = set()
        for ring, items in ITEMS.items():
            marks = [item for item in items if item.kind != "word"]
            for a, b in itertools.combinations(marks, 2):
                if self.opposite_items((ring, a.place), (ring, b.place)):
                    ua = {u for r in READINGS[(ring, a.place)] for u in (r[0], r[-1])}
                    ub = {u for r in READINGS[(ring, b.place)] for u in (r[0], r[-1])}
                    pairs |= set(itertools.product(ua, ub))
        return symmetric(pairs)

    @cached_property
    def steps(self) -> dict[str, list[str]]:
        graph: dict[str, set[str]] = {}
        for x, y in self.neighbours | self.opposite:
            graph.setdefault(x, set()).add(y)
        return {x: sorted(ys) for x, ys in graph.items()}


def symmetric(pairs: set[tuple[str, str]]) -> frozenset[tuple[str, str]]:
    return frozenset({(x, y) for x, y in pairs if x != y and letter(x) and letter(y)} | {(y, x) for x, y in pairs if x != y and letter(x) and letter(y)})


WHEELS = [Wheel.real()] + [Wheel.shuffled(random.Random(SEED * 1000 + k)) for k in range(1, ITEM_DRAWS + 1)]


def sub_class(x: str, y: str, wheel: Wheel) -> str:
    if (x, y) in wheel.neighbours:
        return "N"
    if (x, y) in wheel.opposite:
        return "O"
    if x in GALLOWS and y in GALLOWS:
        return "G"
    return "X"


def e_step(word: tuple[str, ...], i: int) -> bool:
    return word[i] == "e" and ((i > 0 and word[i - 1] in E_CONTEXT) or (i + 1 < len(word) and word[i + 1] in E_CONTEXT))


@dataclass(frozen=True)
class Edit:
    op: str
    unit: str
    other: str
    at: int
    cls: str

    def describe(self) -> str:
        what = f"{self.unit} -> {self.other}" if self.op == "sub" else f"{self.op} {self.unit}"
        return f"{what} at {self.at}: {self.cls}"


def align(a: tuple[str, ...], b: tuple[str, ...], wheel: Wheel) -> tuple[int, int, tuple[Edit, ...]]:
    """The alignment with the fewest edits and, among those, the most named steps: (edits, steps, the edits)."""

    def plus(state, edit):
        d, s, edits = state
        return d + 1, s + (edit.cls != "X"), edits + (edit,)

    def key(state):
        return state[0], -state[1]

    prev = [(0, 0, ())]
    for j in range(len(b)):
        prev.append(plus(prev[-1], Edit("ins", b[j], "", j, "E" if e_step(b, j) else "X")))
    for i in range(len(a)):
        cur = [plus(prev[0], Edit("del", a[i], "", i, "E" if e_step(a, i) else "X"))]
        for j in range(len(b)):
            diagonal = prev[j] if a[i] == b[j] else plus(prev[j], Edit("sub", a[i], b[j], i, sub_class(a[i], b[j], wheel)))
            up = plus(prev[j + 1], Edit("del", a[i], "", i, "E" if e_step(a, i) else "X"))
            left = plus(cur[j], Edit("ins", b[j], "", j, "E" if e_step(b, j) else "X"))
            cur.append(min((diagonal, up, left), key=key))
        prev = cur
    return prev[-1]


def distance(a: tuple[str, ...], b: tuple[str, ...], cap: int = NEAR) -> int:
    """Levenshtein in units, cap + 1 when larger."""
    if abs(len(a) - len(b)) > cap:
        return cap + 1
    prev = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        cur = [i]
        for j, y in enumerate(b, 1):
            cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (x != y)))
        if min(cur) > cap:
            return cap + 1
        prev = cur
    return min(prev[-1], cap + 1)


@dataclass
class Doc:
    """Lines of words, every word all its readings in units, the page of every line."""

    name: str
    lines: list[list[Readings]]
    pages: list[str]
    loci: list[str] | None = None
    written: list[list[str]] | None = None


@dataclass(frozen=True)
class Near:
    first: Readings
    second: Readings
    d: int
    candidates: tuple[tuple[tuple[str, ...], tuple[str, ...]], ...]


DISTANCES: dict[tuple[Readings, Readings], tuple[int, tuple]] = {}
ALIGNED: dict[tuple[tuple[str, ...], tuple[str, ...], int], tuple[int, int, tuple[Edit, ...]]] = {}


def pair_distance(x: Readings, y: Readings) -> tuple[int, tuple]:
    key = (x, y)
    if key not in DISTANCES:
        best, cands = NEAR + 1, []
        for a in x:
            for b in y:
                d = distance(a, b)
                if d < best:
                    best, cands = d, [(a, b)]
                elif d == best and d <= NEAR:
                    cands.append((a, b))
        DISTANCES[key] = (best, tuple(cands))
    return DISTANCES[key]


def best_alignment(near: Near, w: int) -> tuple[int, int, tuple[Edit, ...], tuple]:
    out = None
    for a, b in near.candidates:
        key = (a, b, w)
        if key not in ALIGNED:
            ALIGNED[key] = align(a, b, WHEELS[w])
        found = ALIGNED[key]
        if out is None or (found[0], -found[1]) < (out[0], -out[1]):
            out = (*found, (a, b))
    return out


def neighbouring(doc: Doc) -> tuple[int, int, list[Near]]:
    """(pairs, repeats, near pairs) over the neighbouring words of every line."""
    pairs = repeats = 0
    near = []
    for line in doc.lines:
        for x, y in zip(line, line[1:]):
            pairs += 1
            d, cands = pair_distance(x, y)
            if d == 0:
                repeats += 1
            elif d <= NEAR:
                near.append(Near(x, y, d, cands))
    return pairs, repeats, near


def tally(near: list[Near], w: int) -> dict[str, float]:
    counts = dict.fromkeys(CLASSES, 0)
    for pair in near:
        for edit in best_alignment(pair, w)[2]:
            counts[edit.cls] += 1
    edits = sum(counts.values())
    out = {c: counts[c] / edits if edits else math.nan for c in CLASSES}
    out["geo"] = (counts["N"] + counts["O"]) / edits if edits else math.nan
    out["step"] = (edits - counts["X"]) / edits if edits else math.nan
    out["edits"] = edits
    return out


def measure(doc: Doc, rng: random.Random) -> dict:
    """The one measure: shares of the classes over near neighbouring pairs, z of geo against NULL_WHEELS dealt wheels."""
    pairs, repeats, near = neighbouring(doc)
    real = tally(near, 0)
    nulls = [tally(near, w)["geo"] for w in range(1, NULL_WHEELS + 1)]
    finite = [x for x in nulls if not math.isnan(x)]
    mean = statistics.fmean(finite) if finite else math.nan
    sd = statistics.stdev(finite) if len(finite) > 1 else math.nan
    z = (real["geo"] - mean) / sd if sd and not math.isnan(sd) else math.nan
    return {"pairs": pairs, "repeat": repeats / pairs if pairs else math.nan, "near": len(near) / pairs if pairs else math.nan, "near pairs": len(near), **real, "null mean": mean, "null sd": sd, "excess": real["geo"] - mean, "z": z}


def dealt_in_pages(doc: Doc, rng: random.Random) -> Doc:
    places: dict[str, list[tuple[int, int]]] = {}
    for i, (line, page) in enumerate(zip(doc.lines, doc.pages)):
        places.setdefault(page, []).extend((i, j) for j in range(len(line)))
    lines = [list(line) for line in doc.lines]
    for spots in places.values():
        for (i, j), (a, b) in zip(spots, rng.sample(spots, len(spots))):
            lines[i][j] = doc.lines[a][b]
    return Doc(doc.name, lines, doc.pages)


def timm_copy(word: tuple[str, ...], edits: int, rng: random.Random) -> tuple[str, ...]:
    out = list(word)
    for _ in range(edits):
        action = rng.choice(("substitute", "insert", "delete"))
        if action == "delete" and len(out) > 1:
            del out[rng.randrange(len(out))]
        elif action == "insert" or not out:
            out.insert(rng.randrange(len(out) + 1), rng.choice(LETTERS))
        else:
            k = rng.randrange(len(out))
            out[k] = rng.choice([u for u in LETTERS if u != out[k]])
    return tuple(out)


def side_nulls(doc: Doc, rng: random.Random) -> dict[str, float]:
    """Nulls (b) words dealt inside every page and (c) Timm's copies with arbitrary small edits, both on the real wheel."""
    pairs, _, near = neighbouring(doc)
    real = tally(near, 0)
    real["near"] = len(near) / pairs if pairs else math.nan
    keys = ("near", "geo", "step", "E", "G", "X")
    out = {f"{k}": real[k] for k in keys}
    page = []
    for _ in range(SIDE_DRAWS):
        p, _, n = neighbouring(dealt_in_pages(doc, rng))
        t = tally(n, 0)
        t["near"] = len(n) / p if p else math.nan
        page.append(t)
    timm = []
    for _ in range(SIDE_DRAWS):
        copies = []
        for pair in near:
            a = best_alignment(pair, 0)[3][0]
            b = timm_copy(a, pair.d, rng)
            if b != a:
                copies.append(Near((a,), (b,), distance(a, b, 2 * NEAR), ((a, b),)))
        timm.append(tally(copies, 0))
    for label, draws in (("b", page), ("c", timm)):
        for k in keys:
            if label == "c" and k == "near":
                continue
            xs = [d[k] for d in draws if not math.isnan(d[k])]
            mean = statistics.fmean(xs) if xs else math.nan
            sd = statistics.stdev(xs) if len(xs) > 1 else math.nan
            out[f"{k} {label}"] = mean
            out[f"z {k} {label}"] = (real[k] - mean) / sd if sd else math.nan
    return out


def core_span(r: tuple[str, ...]) -> tuple[int, int] | None:
    high = [i for i, u in enumerate(r) if u in GALLOWS]
    if high:
        lo, hi = high[0], high[-1] + 1
        while lo > 0 and r[lo - 1] == "e":
            lo -= 1
        while hi < len(r) and r[hi] == "e":
            hi += 1
        return lo, hi
    if "e" in r:
        lo = r.index("e")
        hi = lo + 1
        while hi < len(r) and r[hi] == "e":
            hi += 1
        return lo, hi
    return None


WORD_ITEMS = [(ring, item.place) for ring, items in ITEMS.items() for item in items if item.kind == "word"]
SOURCES: dict[tuple[Readings, frozenset], frozenset[ItemId]] = {}


def source_items(word: Readings, exclude: frozenset[ItemId] = frozenset()) -> frozenset[ItemId]:
    """The word items with the longest common run of units touching the word's core (>= SOURCE_RUN), every tie."""
    key = (word, exclude)
    if key in SOURCES:
        return SOURCES[key]

    best, found = SOURCE_RUN - 1, set()
    for r in word:
        span = core_span(r)
        if span is None:
            continue

        for item in WORD_ITEMS:
            if item in exclude:
                continue

            for q in READINGS[item]:
                run = longest_touching(r, q, span)
                if run > best:
                    best, found = run, {item}
                elif run == best and run >= SOURCE_RUN:
                    found.add(item)
    SOURCES[key] = frozenset(found)
    return SOURCES[key]


def longest_touching(r: tuple[str, ...], q: tuple[str, ...], span: tuple[int, int]) -> int:
    best = 0
    for i in range(len(r)):
        for j in range(len(q)):
            k = 0
            while i + k < len(r) and j + k < len(q) and r[i + k] == q[j + k]:
                k += 1
            if k > best and i < span[1] and i + k > span[0]:
                best = k
    return best


def e_only(x: Readings, y: Readings) -> bool:
    """Whether the words differ (distance >= 1) and some readings differ only by e put in or left out next to an e or a gallows (1 or 2)."""
    if pair_distance(x, y)[0] == 0:
        return False
    for a in x:
        for b in y:
            if a != b and abs(len(a) - len(b)) <= NEAR and only_e(a, b):
                return True
    return False


def only_e(a: tuple[str, ...], b: tuple[str, ...]) -> bool:
    inf = 99
    prev = [0]
    for j in range(len(b)):
        prev.append(prev[-1] + 1 if e_step(b, j) else inf)
    for i in range(len(a)):
        cur = [prev[0] + 1 if e_step(a, i) else inf]
        for j in range(len(b)):
            options = [prev[j] if a[i] == b[j] else inf, prev[j + 1] + 1 if e_step(a, i) else inf, cur[j] + 1 if e_step(b, j) else inf]
            cur.append(min(options))
        prev = cur
    return 0 < prev[-1] <= NEAR


@dataclass
class ItemData:
    """What the named hypotheses measure: e-only pairs as source sets, or qo- and o- words as source sets; real = the wheel taken as f57v."""

    pairs: list[tuple[frozenset, frozenset]]
    qo: list[frozenset]
    o: list[frozenset]
    real: int = 0


def opposite_share(pairs: list[tuple[frozenset, frozenset]], wheel: Wheel) -> float:
    """The mean over pairs of the share of source pairs (a, b) standing opposite: tied source items split evenly."""
    if not pairs:
        return math.nan
    return statistics.fmean(sum(wheel.opposite_items(a, b) for a in s1 for b in s2) / (len(s1) * len(s2)) for s1, s2 in pairs)


def sector_diff(data: ItemData, wheel: Wheel) -> float:
    target = quarter(wheel.mid(QOKAR))

    def share(sets):
        sets = [s for s in sets if s]
        return statistics.fmean(sum(quarter(wheel.mid(i)) == target for i in s) / len(s) for s in sets) if sets else math.nan

    return share(data.qo) - share(data.o)


def with_null(value_of, data: ItemData) -> dict:
    x = value_of(WHEELS[data.real])
    xs = [value_of(WHEELS[w]) for w in range(1, len(WHEELS)) if w != data.real]
    xs = [v for v in xs if not math.isnan(v)]
    mean = statistics.fmean(xs) if xs else math.nan
    sd = statistics.stdev(xs) if len(xs) > 1 else math.nan
    return {"value": x, "null mean": mean, "null sd": sd, "excess": x - mean, "z": (x - mean) / sd if sd and not math.isnan(x) else math.nan}


def measure_opposite(data: ItemData, rng: random.Random) -> dict:
    """H-opposite: share of e-only pairs whose source items stand opposite on one ring, against dealt wheels."""
    same = sum(bool(s1 & s2) for s1, s2 in data.pairs) / len(data.pairs) if data.pairs else math.nan
    return {"pairs": len(data.pairs), "same item": same, **with_null(lambda wheel: opposite_share(data.pairs, wheel), data)}


def measure_sector(data: ItemData, rng: random.Random) -> dict:
    """H-qo-sector: share of qo- source items in qokar's quarter minus that of o- words, against dealt wheels."""
    return {"qo words": sum(bool(s) for s in data.qo), "o words": sum(bool(s) for s in data.o), **with_null(lambda wheel: sector_diff(data, wheel), data)}


def item_data(doc: Doc) -> ItemData:
    _, _, near = neighbouring(doc)
    pairs = []
    for pair in near:
        if e_only(pair.first, pair.second):
            s1, s2 = source_items(pair.first), source_items(pair.second)
            if s1 and s2:
                pairs.append((s1, s2))
    qo, o = [], []
    for line in doc.lines:
        for word in line:
            canonical = word[0]
            if canonical[:2] == ("q", "o"):
                qo.append(source_items(tuple(r[1:] for r in word if r[:1] == ("q",)), frozenset({QOKAR})))
            elif canonical[:1] == ("o",):
                o.append(source_items(word, frozenset({QOKAR})))
    return ItemData(pairs, qo, o)


def opposite_plant(data: ItemData, rng: random.Random) -> ItemData:
    real = WHEELS[0]
    pairs = []
    for s1, s2 in data.pairs:
        if rng.random() < 0.5:
            a = rng.choice(sorted(s1))
            target = (real.mid(a) + 180) % 360
            b = min((i for i in WORD_ITEMS if i[0] == a[0] and i != a), key=lambda i: abs(clockwise(real.mid(i), target)))
            s2 = frozenset({b})
        pairs.append((s1, s2))
    return ItemData(pairs, data.qo, data.o)


def sector_plant(data: ItemData, rng: random.Random) -> ItemData:
    target = quarter(WHEELS[0].mid(QOKAR))
    inside = [i for i in WORD_ITEMS if i != QOKAR and quarter(WHEELS[0].mid(i)) == target]
    qo = [frozenset({rng.choice(inside)}) if s and rng.random() < 0.5 else s for s in data.qo]
    return ItemData(data.pairs, qo, data.o)


def manuscript_docs(setting: sources.Sources) -> tuple[dict[str, Doc], list]:
    docs, texts = {}, []
    for hand in HANDS:
        text = setting.pages(hands=hand, layers=("noise",))
        texts.append(text)
        docs[f"hand {hand}"] = doc_of_text(f"hand {hand}", text, SIZE)
    text = setting.page("f66r")
    texts.append(text)
    docs["f66r"] = doc_of_text("f66r", text, None)
    return docs, texts


def doc_of_text(name: str, text, size: int | None) -> Doc:
    lines, pages, loci, written, left = [], [], [], [], size if size is not None else 10**9
    for page in text:
        for paragraph in page.paragraphs:
            for line in paragraph:
                if left <= 0:
                    return Doc(name, lines, pages, loci, written)

                kept = line[:left]
                lines.append([w.readings() for w in kept])
                written.append([w.written for w in kept])
                pages.append(page.name)
                loci.append(kept[0].locus if kept else "")
                left -= len(line)
    return Doc(name, lines, pages, loci, written)


def doc_of_written(text: control.Written) -> Doc:
    return Doc(text.name, [[(w,) for w in line] for line in text.lines], list(text.pages))


SPEC = control.PlantSpec(language="latin", shape="hand 2", stride=STRIDE)
NEGATIVES = ("timm", "substitution", "noise", "null words")
SHOW = ("near", "repeat", "geo", "step", "N", "O", "E", "G", "X", "null mean", "z")
CHANGES = """\
A development look before this run (the prediction above was written before it and is kept as it was): on hand 2
the measure gave geo 0.190 against dealt wheels 0.218 (z -0.9), E 0.086 of the edits, 1708 near pairs; f66r geo
0.147 (z -1.5), 43 near pairs; H-opposite on hand 2 52 e-only pairs, 'some source pair opposite' 0.44 against
0.11 (z 1.9), H-qo-sector diff -0.006 (z -0.1). Changed after it: (1) e-only excludes pairs written alike that
differ only through the readings of sh (shedy shedy); (2) H-opposite takes per pair the share of source pairs that
stand opposite (tied items split evenly) instead of 'some pair opposite', which the tied sources of qokedy (9
items) and qokeedy (4) decided alone. After the first full run (registered 11:01Z) only post hoc lines were added
(which source item pairs make H-opposite, the hands without the pairs touching okey or okeey, the e-variant item
pairs of the wheel); the rules, measures, plants and predictions are as they were.
30 Oct 2026 (battery, phase 3a): the hands, f66r and the plant's book from the battery's setting (transcription and
alphabet; rs_hook beside from the same); every row, its null, the book, the plants, the frames, the negatives, the
side nulls and the synthetic plants from their own streams (box.control streams="row"; before, one stream per
registration through the rows in their order)."""
PREDICTION = """\
plant: z >= 3 in every text (the frame walks on N and O, a repeated word changes by one step); timm, substitution,
noise and the plant's words dealt across the text: z < 3 in at least 90 % of the texts.
manuscript (hands 1, 2, 3, f66r): geo not above the dealt wheels, z < 3 everywhere ("no" where the power reaches,
"weak" on f66r, too few pairs); I201, I206 and I197 found no geometry of the wheel in the words. E is the largest
named class in every hand (>= 25 % of the edits) and far above Timm's arbitrary edits (z c >= 3); G small. Null b:
near pairs more common among neighbours than among words dealt in the page (z b near >= 3, hands 1-3: the known
repeat excess), the class shares of neighbours not different from the page's (|z b| < 3).
H-opposite: z < 3 in every unit (okeey / okey is one pair). H-qo-sector: z < 3 in every unit."""
RULE = control.Rule(
    holds="z >= 3",
    checks=(control.Check("plant", "plant", "z >= 3", "at least 0.9"), *(control.Check(n, n, "z >= 3", "at most 0.1") for n in NEGATIVES)),
    power=control.Power(effect="excess", sd="null sd", reference="plant", share=0.25),
    show=SHOW,
    prediction=PREDICTION,
    changes=CHANGES,
)
ITEM_CHECKS = (control.Check("synthetic plant", "synthetic plant", "z >= 3", "at least 0.9"), control.Check("dealt wheel", "dealt wheel", "z >= 3", "at most 0.1"))
RULE_OPPOSITE = control.Rule(
    holds="z >= 3",
    checks=ITEM_CHECKS,
    power=control.Power(effect="excess", sd="null sd", reference="synthetic plant", share=0.5),
    show=("pairs", "same item", "value", "null mean", "z"),
    prediction="H-opposite (named before the run): e-only neighbouring pairs have their source items opposite on one ring more often than on dealt wheels, z >= 3. Expected: no / weak (z < 3) in every unit.",
    changes=CHANGES,
)
RULE_SECTOR = control.Rule(
    holds="z >= 3",
    checks=ITEM_CHECKS,
    power=control.Power(effect="excess", sd="null sd", reference="synthetic plant", share=0.5),
    show=("qo words", "o words", "value", "null mean", "z"),
    prediction="H-qo-sector (named before the run): the source items of qo- words (q left out, qokar excluded) stand in qokar's quarter more than those of o- words, beyond dealt wheels, z >= 3. Expected: no / weak in every unit.",
    changes=CHANGES,
)


def framed(plant: control.Plant, book: control.Book, rng: random.Random, walk: bool) -> control.Written:
    steps = WHEELS[0].steps
    frames = sorted(steps)
    state = {"frame": None}

    def encode(word: tuple[str, ...], place: control.Place) -> tuple[str, ...]:
        frame = rng.choice(steps[state["frame"]]) if walk and place.index > 0 else rng.choice(frames)
        state["frame"] = frame
        return (frame, *plant.cipher.substitute(word, place))

    return control.write(plant.plain, plant.layout, encode, plant.cipher, book, SPEC, rng, "plant" if walk else "timm")


def main() -> None:
    measure_all(sources.using())


UNITS = ("hand 1", "hand 2", "hand 3", "f66r")


def run(setting: sources.Sources) -> result.Result:
    """The battery: near share and geo z per unit, H-opposite and H-qo-sector z; the verdict of the main rule."""
    runs, verdicts, banner = measure_all(setting)
    main_run = runs["main"]
    numbers = []
    for unit in UNITS:
        name = unit.replace("hand", "ruka")
        numbers += [
            result.Number(f"near {unit}", result.row_value(main_run, unit, "near"), "", f"podíl blízkých sousedních dvojic, {name}"),
            result.Number(f"geo {unit}", result.row_value(main_run, unit, "geo"), "", f"podíl změn po geometrii kola (N + O), {name}"),
            result.Number(f"geo z {unit}", result.row_value(main_run, unit, "z"), "", f"z geo proti přeházenému kolu, {name}"),
            result.Number(f"E {unit}", result.row_value(main_run, unit, "E"), "", f"podíl změn e ±1, {name}"),
            result.Number(f"G {unit}", result.row_value(main_run, unit, "G"), "", f"podíl záměn šibenic, {name}"),
            result.Number(f"opposite z {unit}", result.row_value(runs["opposite"], unit, "z"), "", f"z, H-naproti, {name}"),
            result.Number(f"sector z {unit}", result.row_value(runs["sector"], unit, "z"), "", f"z, H-qo ve čtvrtině qokar, {name}"),
        ]

    def said(key: str, of: str = "main") -> str:
        return " / ".join(result.czech(result.row_value(runs[of], unit, key)) for unit in UNITS)

    plant_share = statistics.fmean(float(r.values["z"]) >= 3 for r in main_run.rows if r.name == "plant")
    passed = result.control_passed(verdicts["main"])
    return result.Result(
        name="neighbour_wheel_steps",
        title="Žvatlání jako krok na kole",
        question="Jsou malé změny mezi skoro stejnými sousedními slovy řádku kroky na kole f57v (sousední nebo protější položka) víc, než dá náhoda?",
        sentence=f"Blízké sousední dvojice (editační vzdálenost 1 až 2) ruce 1 / 2 / 3 / f66r {said('near')}; podíl změn po geometrii kola {said('geo')} (z proti přeházenému kolu {said('z')}); `e` ±1 {said('E')}, záměna šibenic {said('G')}; H-naproti z {said('z', 'opposite')}, H-qo ve čtvrtině `qokar` z {said('z', 'sector')}.",
        numbers=tuple(numbers),
        null=f"kolo s položkami rozdanými znovu ({NULL_WHEELS} kol, u pojmenovaných hypotéz {ITEM_DRAWS})",
        check=result.Check(passed, f"latina s rámem, který jde po kole krok za krokem, má vyjít se z ≥ 3 aspoň v 0,9 textů (vyšla v {result.czech(plant_share)}), Timm, substituce, šum a rozdaná slova ne" + (", prošla." if passed else ", neprošla."), (result.Number("plant share", plant_share, "", "podíl textů plantu se z ≥ 3"),), bounds=result.control_bounds(main_run)),
        verdict=result.from_control(verdicts["main"].word),
        facts=("I213",),
        reads="jednotky abecedy kola se všemi čteními po výskytu, ruce 1, 2, 3 (10 000 tokenů, vrstva noise) a f66r; vedle háček r/s; kniha plantu přes box.control.hands (MDL)",
        banner=banner,
    )


def measure_all(setting: sources.Sources) -> tuple[dict, dict, str]:
    started = time.time()
    hands = control.hands(alphabet=setting.alphabet, reading=setting.transcription)
    docs, texts = manuscript_docs(setting)
    docs_rs, texts_rs = manuscript_docs(setting.hooked())
    made = {"alphabet": setting.alphabet, "streams": "row"}
    run = control.Control(NAME, RULE, measure, SEED, SPEC, __file__, **made)
    run_opposite = control.Control(f"{NAME}: H-opposite", RULE_OPPOSITE, measure_opposite, SEED + 1, None, __file__, **made)
    run_sector = control.Control(f"{NAME}: H-qo-sector", RULE_SECTOR, measure_sector, SEED + 2, None, __file__, **made)
    banner = sources.banner(*hands.values(), *texts, *texts_rs)
    print(run.header(banner))
    print(run_opposite.header())
    print(run_sector.header())
    print(wheel_summary())

    book = control.Book.of(hands, run.stream("book"))
    side: dict[str, dict] = {}
    for plant in control.plants(SPEC, book, hands, run.stream("plants")):
        written = {"plant": framed(plant, book, run.stream("plant", plant.name), True), "timm": framed(plant, book, run.stream("timm", plant.name), False)}
        written["substitution"] = control.negative("substitution", plant, book, SPEC, run.stream("substitution", plant.name))
        written["noise"] = control.negative("noise", plant, book, SPEC, run.stream("noise", plant.name))
        written["null words"] = control.null_text(written["plant"], "words", run.stream("null words", plant.name))
        for name, text in written.items():
            run.candidate(name, plant.name, doc_of_written(text))
        side[f"plant {plant.name}"] = side_nulls(doc_of_written(written["plant"]), run.stream("side", "plant", plant.name))
        side[f"timm {plant.name}"] = side_nulls(doc_of_written(written["timm"]), run.stream("side", "timm", plant.name))
        print(f"  {plant.name}  [{time.time() - started:.0f} s]", file=sys.stderr, flush=True)
        run.post_hoc("book words", plant.name, doc_of_written(control.negative("book words", plant, book, SPEC, run.stream("book words", plant.name))))

    for unit, doc in docs.items():
        run.manuscript(unit, doc)
        side[unit] = side_nulls(doc, run.stream("side", unit))
        print(f"  {unit}  [{time.time() - started:.0f} s]", file=sys.stderr, flush=True)
    for unit, doc in docs_rs.items():
        run.manuscript(f"{unit} rs_hook", doc, verdict=False)
    verdict = run.verdict()
    print(run.report(verdict))
    print(side_table(side))

    items = {unit: item_data(doc) for unit, doc in docs.items()}
    verdicts = {}
    for control_run, plant_of in ((run_opposite, opposite_plant), (run_sector, sector_plant)):
        for unit, data in items.items():
            for k in range(SYNTHETIC_DRAWS):
                control_run.candidate("synthetic plant", unit, plant_of(data, control_run.stream("synthetic plant", unit, k)))
            for w in range(1, NULL_WHEELS + 1):
                control_run.candidate("dealt wheel", unit, ItemData(data.pairs, data.qo, data.o, w))
        for unit, data in items.items():
            control_run.manuscript(unit, data)
        verdicts[control_run.name] = control_run.verdict()
        print(control_run.report(verdicts[control_run.name]))
    print(cluster_post_hoc())
    print(opposite_post_hoc(items))
    print(examples(docs, items))
    print(f"\ndone in {time.time() - started:.0f} s; {len(DISTANCES)} word pairs, {len(ALIGNED)} alignments cached")
    return {"main": run, "opposite": run_opposite, "sector": run_sector}, {"main": verdict, "opposite": verdicts[run_opposite.name], "sector": verdicts[run_sector.name]}, banner


def wheel_summary() -> str:
    real = WHEELS[0]
    nulls = WHEELS[1 : NULL_WHEELS + 1]
    out = ["", "WHEEL STEPS (f57v, box.sources.wheel): unit pairs counted as N and O (ordered pairs / 2)"]
    out.append(f"  N {len(real.neighbours) // 2} pairs: {' '.join(sorted(f'{x}-{y}' for x, y in real.neighbours if x < y))}")
    out.append(f"  O {len(real.opposite) // 2} pairs: {' '.join(sorted(f'{x}-{y}' for x, y in real.opposite if x < y))}")
    out.append(f"  dealt wheels (null a, {len(nulls)}): N {statistics.median(len(w.neighbours) // 2 for w in nulls):.0f} pairs, O {statistics.median(len(w.opposite) // 2 for w in nulls):.0f} pairs (median)")
    out.append(f"  tolerance of 'opposite': {', '.join(f'ring {r} {t:.2f} deg' for r, t in TOLERANCE.items())}")
    out.append(f"  qokar ring 1 item {QOKAR[1]} at {WHEELS[0].mid(QOKAR):.2f} deg, quarter {quarter(WHEELS[0].mid(QOKAR)) + 1} (quarters start {', '.join(f'{q:.2f}' for q in QUARTERS)})")
    out.append(f"  letter units of the wheel (Timm's alphabet, null c): {' '.join(LETTERS)}")
    return "\n".join(out)


def side_table(side: dict[str, dict]) -> str:
    keys = ("near", "near b", "z near b", "geo", "geo b", "z geo b", "geo c", "z geo c", "E", "E b", "z E b", "E c", "z E c", "G", "z G c", "X", "z X b", "z X c")
    out = ["", "=" * 110, "NULLS b (words dealt in the page, 20 draws) AND c (Timm: the first word copied with as many arbitrary edits, 20 draws); real wheel", "(registered in the prediction; not part of the verdict rule)", "  " + f"{'text':24}" + "".join(f"{k:>9}" for k in keys)]
    for name, values in side.items():
        out.append("  " + f"{name[:24]:24}" + "".join(f"{values.get(k, math.nan):>9.3f}" for k in keys))
    return "\n".join(out)


def cluster_post_hoc() -> str:
    """Post hoc: the ring 1 items with ok or q, the axial concentration of their angles against ring 1 dealt anew."""
    chosen = [(1, item.place) for item in ITEMS[1] if any(("o", "k") == r[i : i + 2] for r in READINGS[(1, item.place)] for i in range(len(r) - 1)) or item.text.startswith("q")]

    def axial(wheel: Wheel, k: int) -> float:
        angles = [math.radians(wheel.mid(i)) * k for i in chosen]
        return math.hypot(sum(math.cos(a) for a in angles), sum(math.sin(a) for a in angles)) / len(angles)

    out = ["", "=" * 110, "POST HOC (side stream, outside every rule): ring 1 items with ok or q, two opposite clusters?"]
    out.append("  items: " + ", ".join(f"{ITEMS[1][p].text} {WHEELS[0].mid((1, p)):.1f}" for _, p in chosen))
    for k, label in ((2, "axial R (doubled angles: two opposite clusters)"), (1, "R (one cluster)")):
        x = axial(WHEELS[0], k)
        xs = [axial(w, k) for w in WHEELS[1:]]
        mean, sd = statistics.fmean(xs), statistics.stdev(xs)
        out.append(f"  {label}: f57v {x:.3f}, ring 1 dealt anew {mean:.3f} sd {sd:.3f}, z {(x - mean) / sd:+.2f}, {sum(v >= x for v in xs)} of {len(xs)} dealt wheels as high")
    return "\n".join(out)


def opposite_post_hoc(items: dict[str, ItemData]) -> str:
    """Post hoc: which source item pairs make H-opposite, the units without okey / okeey, and the wheel's own e-variant item pairs."""
    real = WHEELS[0]
    pivot = {i for i in WORD_ITEMS if ITEMS[i[0]][i[1]].text in ("okey", "okeey")}
    out = ["", "=" * 110, "POST HOC (side stream, outside every rule): what H-opposite stands on"]
    for unit, data in items.items():
        weight: dict[tuple[str, str], float] = {}
        for s1, s2 in data.pairs:
            for a in s1:
                for b in s2:
                    if real.opposite_items(a, b):
                        key = tuple(sorted((ITEMS[a[0]][a[1]].text, ITEMS[b[0]][b[1]].text)))
                        weight[key] = weight.get(key, 0) + 1 / (len(s1) * len(s2))
        rest = ItemData([(s1, s2) for s1, s2 in data.pairs if not (s1 | s2) & pivot], data.qo, data.o)
        r = measure_opposite(rest, None)
        made = ", ".join(f"{a}/{b} {w:.2f} pairs" for (a, b), w in sorted(weight.items(), key=lambda kv: -kv[1])) or "none"
        out.append(f"  {unit}: opposite made by {made}; without the {len(data.pairs) - len(rest.pairs)} pairs touching okey or okeey: {r['pairs']} pairs, value {r['value']:.4f}, null {r['null mean']:.4f}, z {r['z']:+.2f}")
    variants = []
    for ring, ring_items in ITEMS.items():
        words = [item for item in ring_items if item.kind == "word"]
        for a, b in itertools.combinations(words, 2):
            if e_only(tuple(READINGS[(ring, a.place)]), tuple(READINGS[(ring, b.place)])):
                variants.append(((ring, a.place), (ring, b.place)))
    listed = ", ".join(f"ring {x[0]} {ITEMS[x[0]][x[1]].text} / {ITEMS[y[0]][y[1]].text} {abs(clockwise(real.mid(x), real.mid(y))):.1f} deg" for x, y in variants)
    count = lambda wheel: sum(wheel.opposite_items(x, y) for x, y in variants)
    nulls = [count(w) for w in WHEELS[1:]]
    out.append(f"  word items of one ring differing only by e: {listed}; opposite on f57v {count(real)}, on dealt wheels mean {statistics.fmean(nulls):.3f}, as many or more in {sum(v >= count(real) for v in nulls)} of {len(nulls)}")
    return "\n".join(out)


def examples(docs: dict[str, Doc], items: dict[str, ItemData]) -> str:
    out = ["", "=" * 110, f"EXAMPLES: the line {EXAMPLE_LINE} (RemoteFox's 'qokeey qokey qokeed okedy'; not on f66r, found here) and every e-only pair of f66r"]
    found = None
    for page in sources.pages(only=frozenset({EXAMPLE_LINE.split(".")[0]})):
        for line in page.lines():
            if line and line[0].locus == EXAMPLE_LINE:
                found = line
    if found is not None:
        out.append(f"  {EXAMPLE_LINE} ({found[0].source.reading}, hand {found[0].hand}): {' '.join(w.written for w in found)}")
        for x, y in zip(found, found[1:]):
            out.append("    " + describe_pair(x.written, x.readings(), y.written, y.readings()))
    doc = docs["f66r"]
    out.append("  f66r, neighbouring pairs that differ only in e of the core:")
    for line, written, locus in zip(doc.lines, doc.written, doc.loci):
        for k in range(len(line) - 1):
            if e_only(line[k], line[k + 1]):
                out.append(f"    {locus}: " + describe_pair(written[k], line[k], written[k + 1], line[k + 1]))
    return "\n".join(out)


def describe_pair(a: str, ra: Readings, b: str, rb: Readings) -> str:
    d, cands = pair_distance(ra, rb)
    s1, s2 = source_items(ra), source_items(rb)
    where = lambda s: ", ".join(f"r{i[0]}#{i[1]} {ITEMS[i[0]][i[1]].text} {WHEELS[0].mid(i):.1f}" for i in sorted(s)) or "-"
    relation = ""
    if s1 and s2:
        if s1 & s2:
            relation = "same item"
        elif any(WHEELS[0].opposite_items(x, y) for x in s1 for y in s2):
            relation = "OPPOSITE"
        else:
            gaps = [abs(clockwise(WHEELS[0].mid(x), WHEELS[0].mid(y))) for x in s1 for y in s2 if x[0] == y[0]]
            relation = f"same ring, {min(gaps):.1f} deg apart" if gaps else "other rings"
    head = f"{a} -> {b}: distance {d if d <= NEAR else f'> {NEAR}'}"
    if 0 < d <= NEAR:
        found = best_alignment(Near(ra, rb, d, cands), 0)
        head += f" [{'; '.join(e.describe() for e in found[2])}]" + (" e-only" if e_only(ra, rb) else "")
    return f"{head}; sources {where(s1)} | {where(s2)}; {relation}"


if __name__ == "__main__":
    main()
