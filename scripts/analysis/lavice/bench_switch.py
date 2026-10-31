"""
Does the bench mark the place where the scribe switches the ring he copies from?

RemoteFox (TODO, 26 Oct 2026): "this simply has to be verified"; "the first letter I copy at once from ring 2/4 I put
into a bench, to stress it". The bench here is a tall sign in a bench (canon: e X e, `sh` = a bench with d / s / r /
y); bare `ch` = e e is not a bench. Known and not redone: I215 (the bench is the shape of the e run after a tall sign,
`sh` the same bench), I216, I217 (no jump of the wheel around a bench), I218 (bench against written-out e: by the
page weakly, chosen by where the prefix's bench stroke stands; in hand 1 a bench at the word's start 0.91).

Words    box.sources.pages(hands=h), hands 1, 2, 3: his reading where he read the page (f49v, hand 1), ZL elsewhere,
         the main form of a word (his {a|b} variants not used), words with ? out (they break the line's chain).
         f66r (hand 5): the text lines of box.sources.f66r.blocks(by="paper") (his paper reading's blocks), a row
         beside. rs_hook: the same with sources.RS_HOOK, rows beside.
Readings of a bench (two, each its own registered measure):
  canon  e X e in the orders X e e / e X e / e e X (X: the gallows k t p f, for `sh` s r d y: the canon of 26 Oct, the
         letters of box.sources.CANON.sh_letters).
  mark   his sentence word for word: the bench is the letter X stressed, its e's are the mark (X alone; `sh` s|r|d|y).
         It goes against the axiom "the scribe adds nothing" (26 Oct); it is his variant, tested apart.
On the wheel (box.wheel as scripts/analysis/slovo/icount_instruction.py places words: discs 12|34, a thread, 1-2 pieces of one
line, fewest pieces only; icount_instruction.Fit): every word of a line gets its placements; the line's chain
takes for the first word the placement nearest (box.wheel.step_between) to any of the next word's, for every next
word the one nearest to the previous word's chosen one. A piece start is a switch when its ring differs from the
ring of the piece before it: inside the word the word's first piece, at the word's start the previous word's last
piece (a line's first word, or after a word that does not place: no previous ring).
Sites    the places a bench could stand without changing the word's units: mark = every bench and every bare X of
         the bench letters (k t p f s r d y); canon = every bench and every written-out X e e (X then `ch` / `e e`).
         Class: k, t, p, f, sh (s r d y).
Measure  per (reading, rule): the share of benches that stand at a switch. canon: the first unit of a piece that
         switches lies in the bench's three units; mark: the piece that switches starts at the bench's letter.
         rule any: any switch; rule 24 (his precise variant): a switch into ring 2 or 4.
Null     (decided, why) the bench labels permuted among the sites of the same page, class, unit before (word start /
         q / o / e / y / other) and unit after (end / e / a-family, i, n / y / o / other). It keeps the page (the
         wheel set per page), the bench on a tall sign with what follows it (I215), the prefix that picks the bench
         (I218: the bench at the word's start in hand 1, the prefix's stroke) and the seam (the units of every word
         stay; a word-start site stays a word-start site). A site that gets the bench is placed again by the same
         code (its word with that site as a bench, the previous word's chosen placement kept; the next word is not
         moved: an approximation). NULL_DRAWS draws; z = (real - null mean) / null sd.
Control  box.control, registered before anything is measured. Plants in the hand's shape (its pages, lines, words
         per line; Latin letters of geo_readback.PLANT_TEXT, a letter a word) written by wave 2's machine
         (geo_readback2.Wheel.written: verbose = the ring 4 glyph on the line in front when there is one, then the
         whole item of the output ring under a thread, geometry T34, the beak one place a word, beak and origin drawn
         per page), the output alternating 1-3 or 3-1 by the word's order in its line (out alt13 / alt31, drawn per
         page); 4 % local slips and F 0.1 foreign units (box.control.plant.scribe), after the benches.
  plant (mark)  the first letter of every piece that switches ring (any) / of every glyph taken from ring 4 at a
                switch (24), when it is a bench letter, is put into a bench (e's added); as many benches as the hand
                has per word (the switches marked are drawn), at most all.
  plant (draw)  the same, but canon: only where the letter is followed by e e on the wheel, drawn as the bench
                (nothing added); all such places.
  plant neg     the same base text, as many benches at random sites (any position).
  dealt         the manuscript with its benches dealt among the sites of the same page and class (any position).
Checks per measure: its plant median z >= 3; plant neg and dealt z >= 3 in at most 0.1 of their texts.

What is merged: nothing beyond the canon (all alternatives, `sh` with y); `p` / `f` apart; the a family one unit.

Changes   30 Oct 2026 (battery, phase 3a): the hands, the plants' shim and f66r from the battery's setting
          (transcription and alphabet; rs_hook beside from the same); every row draws its null from its own stream
          (box.control streams="row"); the plants and the dealt texts keep their seeds per hand and replicate.

Run from data/: PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/lavice/bench_switch.py > bench_switch_run.txt
"""

from __future__ import annotations

import sys
import math
import time
import random
import argparse
import itertools
import numpy as np
from box.control import streams
from box.plaintext import latin17
from box.wheel import machine_spaces
from box.wheel import icount

from box import report
from box import result
from box import control
from box import sources
from box import wheel
from collections import Counter
from dataclasses import field
from dataclasses import dataclass
from box.control.plant import scribe

COST = "heavy"
SEED = 2741
HANDS = ("1", "2", "3")
READINGS = ("mark", "canon")
RULES = ("any", "24")
GALLOWS = ("k", "t", "p", "f")
SH = sources.CANON.sh_letters
CLASS_OF = {**{g: g for g in GALLOWS}, **{x: "sh" for x in SH}}
LETTERS = {**{g: (g,) for g in GALLOWS}, "sh": SH}
NULL_DRAWS = 500
REPLICATES = 2
SLIPS = 0.04
FOREIGN = 0.1
MAX_READINGS = 1500
INTO = (2, 4)
SHOW = ("sites", "benches", "movable", "rate", "null mean", "sd", "excess", "z")

PREDICTION = """\
RemoteFox (26 Oct): the first letter copied at once from ring 2/4 goes into a bench, to stress it.
Mine (the agent's, before any number of this script; seen only I215-I218, the wave 2 writer and how often it puts a
  ring 4 glyph in front, 932 of 2312 cells): the mark plants pass (any and 24); the draw plants (canon, nothing added)
  are rare and may fail, then canon is under resolution (the probe on hand 2: draw 24 has no place at all: wave 2's
  thread never puts e e after a ring 4 glyph, so canon 24 cannot pass); plant neg and dealt under 3. Manuscript: under 3 in hands 2
  and 3 for every measure (I215: the bench is the shape of the e run after a tall sign; I217: no jump around it);
  hand 1 maybe above (I218: hand 1's benches stand at the word's start, which the null holds, so I expect under 3
  there too, weakly).
Rules (fixed before the run): z >= 3 holds; checks: plant median z >= 3, plant neg and dealt z >= 3 in at most 0.1;
  power 0.5 x the median excess of the plant, at 0.8. A failed check: under resolution, no word. rs_hook and f66r
  are rows beside, no verdict."""


@dataclass(frozen=True)
class Slot:
    """A unit of a word: plain (its alternatives) or a bench of a class."""

    alts: tuple[tuple[str, ...], ...] = ()
    bench: str = ""


Word = tuple[Slot, ...]


@dataclass(frozen=True)
class Site:
    """Where a bench could stand: the slots it takes (first, last + 1), its class, whether it is a bench."""

    first: int
    last: int
    cls: str
    bench: bool


@dataclass
class Text:
    """Pages of lines of words (None = a word out); the hand's benches per word for the plants."""

    name: str
    pages: list[tuple[str, list[list[Word | None]]]]

    def words(self) -> list[Word]:
        return [w for _, lines in self.pages for line in lines for w in line if w is not None]

    def benches_per_word(self) -> float:
        words = self.words()
        return sum(s.bench != "" for w in words for s in w) / max(1, len(words))


def plain(unit: str) -> Slot:
    return Slot(((unit,),))


def is_bench(group: tuple[tuple[str, ...], ...]) -> str:
    """The class of a bench group of the canon (every alternative two e and one bench letter), else ""."""
    letters = set()
    for alt in group:
        if len(alt) != 3 or sorted(alt).count("e") != 2:
            return ""
        letters |= {u for u in alt if u != "e"}
    if not letters or not letters <= set(CLASS_OF):
        return ""
    classes = {CLASS_OF[x] for x in letters}
    return classes.pop() if len(classes) == 1 else ""


def word_of(word) -> Word | None:
    if "?" in word.written:
        return None
    return tuple(Slot((), cls) if (cls := is_bench(group)) else Slot(tuple(group)) for group in word.units)


def manuscript_text(text, name: str) -> Text:
    pages = []
    for page in text:
        lines = [[word_of(w) for w in line] for paragraph in page.paragraphs for line in paragraph]
        pages.append((page.name, lines))
    return Text(name, pages)


def f66r_text(setting: sources.Sources = sources.using()) -> Text:
    """The text lines of f66r in the order of his paper blocks (box.sources.f66r.blocks(by="paper"))."""
    page = list(setting.page("f66r"))[0]
    by_locus = {line[0].locus: line for paragraph in page.paragraphs for line in paragraph if line}
    lines = [[word_of(w) for w in by_locus[locus]] for block in sources.f66r.blocks(by="paper") for locus in block.lines if locus in by_locus]
    return Text("f66r", [("f66r", lines)])


def slot_alts(slot: Slot, reading: str) -> tuple[tuple[str, ...], ...]:
    if not slot.bench:
        return slot.alts
    if reading == "mark":
        return tuple((x,) for x in LETTERS[slot.bench])
    return tuple(order for x in LETTERS[slot.bench] for order in ((x, "e", "e"), ("e", x, "e"), ("e", "e", x)))


def starts_of(word: Word, reading: str) -> list[int] | None:
    """The unit index where every slot starts (and the end); None when a slot's alternatives differ in length."""
    out, at = [], 0
    for slot in word:
        lengths = {len(a) for a in slot_alts(slot, reading)}
        if len(lengths) != 1:
            return None
        out.append(at)
        at += lengths.pop()
    return out + [at]


def readings_of(word: Word, reading: str) -> tuple[tuple[str, ...], ...]:
    choices = [slot_alts(slot, reading) for slot in word]
    if math.prod(len(c) for c in choices) > MAX_READINGS:
        return ()
    return tuple(dict.fromkeys(tuple(itertools.chain.from_iterable(c)) for c in itertools.product(*choices)))


def single(slot: Slot) -> str:
    """The class of a plain slot whose every alternative is one bench letter of one class, else ""."""
    if slot.bench or not slot.alts or any(len(a) != 1 or a[0] not in CLASS_OF for a in slot.alts):
        return ""
    classes = {CLASS_OF[a[0]] for a in slot.alts}
    return classes.pop() if len(classes) == 1 else ""


def ee_after(word: Word, j: int) -> int:
    """How many slots after j spell exactly e e (1: `ch`, 2: e, e), 0 when they do not."""
    if j + 1 < len(word) and word[j + 1].alts == (("e", "e"),):
        return 1
    if j + 2 < len(word) and word[j + 1].alts == (("e",),) and word[j + 2].alts == (("e",),):
        return 2
    return 0


def sites_of(word: Word, reading: str) -> list[Site]:
    out = []
    for j, slot in enumerate(word):
        if slot.bench:
            out.append(Site(j, j + 1, slot.bench, True))
        elif cls := single(slot):
            if reading == "mark":
                out.append(Site(j, j + 1, cls, False))
            elif k := ee_after(word, j):
                out.append(Site(j, j + 1 + k, cls, False))
    return out


def as_bench(word: Word, site: Site) -> Word:
    return word[: site.first] + (Slot((), site.cls),) + word[site.last :]


def as_plain(word: Word, site: Site, reading: str) -> Word:
    """A bench written out: mark = its letter bare, canon = its letter then `ch` (e e)."""
    letter = Slot(tuple((x,) for x in LETTERS[site.cls]))
    tail = () if reading == "mark" else (Slot((("e", "e"),)),)
    return word[: site.first] + (letter,) + tail + word[site.last :]


def unit_class(unit: str, before: bool) -> str:
    if unit == "":
        return "start" if before else "end"
    if unit in ("e", "y", "o") or (before and unit == "q"):
        return unit
    if not before and (unit[0] == "a" or unit[0] in "in"):
        return "a"
    return "other"


def neighbour(word: Word, site: Site, reading: str, before: bool) -> str:
    j = site.first - 1 if before else site.last
    if not 0 <= j < len(word):
        return unit_class("", before)
    alts = slot_alts(word[j], reading)
    classes = {unit_class(a[-1] if before else a[0], before) for a in alts if a}
    return classes.pop() if len(classes) == 1 else "other"


def split(placement) -> list[int]:
    """The unit index where every piece of a placement starts."""
    reading = placement.reading
    if len(placement.pieces) == 1:
        return [0]
    for k in range(1, len(reading)):
        if reading[:k] in placement.pieces[0].readings and reading[k:] in placement.pieces[1].readings:
            return [0, k]
    raise ValueError(f"cannot split {reading} into {[p.describe() for p in placement.pieces]}")


class Chain:
    """Placements on the wheel (icount_instruction.Fit) and the line's chain of nearest placements."""

    def __init__(self) -> None:
        self.fit = icount.Fit()
        self._steps: dict = {}

    def placed(self, word: Word | None, reading: str) -> list:
        if word is None:
            return []
        readings = readings_of(word, reading)
        return self.fit.placed(readings) if readings else []

    def step(self, a, b) -> float:
        key = (a, b)
        if key not in self._steps:
            self._steps[key] = wheel.step_between(a, b, self.fit.discs)[0]
        return self._steps[key]

    def choose(self, options: list, previous, following: list):
        if not options:
            return None
        if previous is not None:
            return min(options, key=lambda c: self.step(previous, c))
        if following:
            return min(options, key=lambda c: min(self.step(c, f) for f in following))
        return options[0]


def indicator(placement, previous, start: int, width: int) -> tuple[bool, bool] | None:
    """(switch, switch into ring 2 / 4) at a site of units [start, start + width); None: the word's start without a previous ring."""
    starts = split(placement)
    rings = [p.ring for p in placement.pieces]
    hit_any = hit_24 = False
    for k, b in enumerate(starts):
        if not start <= b < start + width:
            continue
        before = rings[k - 1] if k else (previous.pieces[-1].ring if previous is not None else None)
        if before is None:
            return None
        if rings[k] != before:
            hit_any = True
            hit_24 = hit_24 or rings[k] in INTO
    return hit_any, hit_24


@dataclass
class Sites:
    """One text's sites under one reading, as arrays: bench label, the indicators if the site holds the bench, stratum."""

    label: np.ndarray
    switch: dict[str, np.ndarray]
    strata: np.ndarray
    words: int
    placed: int
    benches_all: int
    examples: list = field(default_factory=list)


def sites_table(text: Text, reading: str, chain: Chain, keep_examples: int = 0) -> Sites:
    rows, keys = [], []
    words = placed_count = benches_all = 0
    examples = []
    for page, lines in text.pages:
        for line in lines:
            options = [chain.placed(w, reading) for w in line]
            chosen = []
            for n, word in enumerate(line):
                previous = chosen[n - 1] if n else None
                following = options[n + 1] if n + 1 < len(line) else []
                chosen.append(chain.choose(options[n], previous, following))
            for n, word in enumerate(line):
                if word is None:
                    continue
                words += 1
                sites = sites_of(word, reading)
                benches_all += sum(s.bench for s in sites)
                if chosen[n] is None:
                    continue
                placed_count += 1
                previous = chosen[n - 1] if n else None
                following = options[n + 1] if n + 1 < len(line) else []
                starts = starts_of(word, reading)
                for site in sites:
                    key = (page, site.cls, neighbour(word, site, reading, True), neighbour(word, site, reading, False))
                    if site.bench:
                        if starts is None:
                            continue
                        found = indicator(chosen[n], previous, starts[site.first], starts[site.last] - starts[site.first])
                        if found is not None and len(examples) < keep_examples and (found[0] or len(examples) < keep_examples // 2):
                            examples.append((word, chosen[n], previous, site, found))
                    else:
                        moved = as_bench(word, site)
                        mstarts = starts_of(moved, reading)
                        option = chain.choose(chain.placed(moved, reading), previous, following)
                        if mstarts is None or option is None:
                            continue
                        found = indicator(option, previous, mstarts[site.first], mstarts[site.first + 1] - mstarts[site.first])
                    if found is None:
                        continue
                    rows.append((site.bench, found[0], found[1]))
                    keys.append(key)
    arr = np.array(rows, dtype=bool).reshape(-1, 3)
    return Sites(arr[:, 0], {"any": arr[:, 1], "24": arr[:, 2]}, icount.groups(keys), words, placed_count, benches_all, examples)


EMPTY = Sites(np.zeros(0, dtype=bool), {"any": np.zeros(0, dtype=bool), "24": np.zeros(0, dtype=bool)}, np.zeros(0, dtype=np.int64), 0, 0, 0)


def movable_benches(label: np.ndarray, strata: np.ndarray) -> int:
    """Benches in a stratum that also holds a site without one (the others never move under the null)."""
    if not len(label):
        return 0
    has_plain = np.bincount(strata, weights=~label, minlength=strata.max() + 1) > 0
    return int((label & has_plain[strata]).sum())


def measure_for(rule: str):
    def measure(data: Sites, rng: random.Random) -> dict:
        label, hit, strata = data.label, data.switch[rule], data.strata
        n = int(label.sum())
        head = {"sites": len(label), "benches": n, "movable": movable_benches(label, strata)}
        if n == 0:
            return head | {"rate": math.nan, "null mean": math.nan, "sd": math.nan, "excess": math.nan, "z": math.nan}
        real = float((label & hit).sum()) / n
        nrng = np.random.default_rng(rng.randrange(2**32))
        nulls = np.array([float((label[icount.within(strata, nrng)] & hit).sum()) / n for _ in range(NULL_DRAWS)])
        mean, sd = float(nulls.mean()), float(nulls.std(ddof=1))
        return head | {"rate": real, "null mean": mean, "sd": sd, "excess": real - mean, "z": (real - mean) / sd if sd else math.nan}

    measure.__name__ = f"measure_{rule}"
    return measure


def rule_of(reading: str, rule: str) -> control.Rule:
    what = {"any": "benches at a switch of the ring", "24": "benches at a switch into ring 2 / 4 (his precise variant)"}[rule]
    return control.Rule(
        holds="z >= 3",
        checks=(
            control.Check("K1", "plant", "z >= 3"),
            control.Check("K2", ("plant neg", "dealt"), "z >= 3", "at most 0.1"),
        ),
        power=control.Power(effect="excess", sd="sd", reference="plant", share=0.5),
        show=SHOW,
        prediction=f"({reading} {rule}) {what}, bench read as {'its letter (the e as a mark)' if reading == 'mark' else 'e X e (canon)'}\n{PREDICTION}",
        changes=__doc__.split("Changes   ")[1].split("\n\nRun from")[0],
    )


VERBOSE = {r: machine_spaces.Batch(unit="verbose", shape="thread", piece="whole", step="none", geometry="T34", output=f"r{r}") for r in (1, 3)}
CORE = {r: machine_spaces.Batch(unit="letter", shape="thread", piece="whole", step="none", geometry="T34", output=f"r{r}") for r in (1, 3)}


@dataclass
class Base:
    """A plant before the benches: per word its units, and the piece starts (index, ring, ring before)."""

    page: str
    line: int
    units: tuple[str, ...]
    starts: tuple[tuple[int, int, int | None], ...]


def write_base(layout: list[tuple[str, list[int]]], letters: list[int], rng: random.Random) -> list[Base]:
    """Wave 2's machine over the hand's layout: verbose (ring 4 glyph in front), thread, whole, T34, out alt13 / alt31 drawn per page."""
    cells = machine_spaces.real_wheel()
    out, at = [], 0
    for page, lengths in layout:
        sigma, origin = rng.randrange(machine_spaces.NPOS), rng.randrange(machine_spaces.NPLACE)
        first = rng.choice((1, 3))
        ring_before = None
        for k, length in enumerate(lengths):
            for n in range(length):
                ring = first if n % 2 == 0 else 4 - first
                place = (origin + letters[at % len(letters)]) % machine_spaces.NPLACE
                at += 1
                offset = (place - sigma) % machine_spaces.NPLACE
                full, _ = cells.written(VERBOSE[ring], ring, sigma, offset)
                core, _ = cells.written(CORE[ring], ring, sigma, offset)
                prefix = len(full) - len(core)
                starts = ((0, 4, ring_before), (1, ring, 4)) if prefix else ((0, ring, ring_before),)
                out.append(Base(page, k, full, starts))
                ring_before = ring
                sigma = (sigma + 1) % machine_spaces.NPOS
    return out


def eligible(base: Base, rule: str, flavour: str) -> list[int]:
    """Units of a word where the plant puts a bench: a piece start that switches ring (24: into ring 4), a bench letter; draw: e e after it."""
    out = []
    for index, ring, before in base.starts:
        if ring == before or (rule == "24" and ring not in INTO) or index >= len(base.units) or base.units[index] not in CLASS_OF:
            continue
        if flavour == "draw" and base.units[index + 1 : index + 3] != ("e", "e"):
            continue
        out.append(index)
    return out


def anywhere(base: Base, flavour: str) -> list[int]:
    if flavour == "mark":
        return [k for k, u in enumerate(base.units) if u in CLASS_OF]
    return [k for k, u in enumerate(base.units) if u in CLASS_OF and base.units[k + 1 : k + 3] == ("e", "e")]


def benched(units: tuple[str, ...], marks: set[int], flavour: str) -> tuple[str, ...]:
    out, k = [], 0
    while k < len(units):
        if k in marks:
            out.append(f"[{CLASS_OF[units[k]]}]")
            k += 1 if flavour == "mark" else 3
        else:
            out.append(units[k])
            k += 1
    return tuple(out)


def plant_texts(bases: list[Base], rule: str, flavour: str, per_word: float, shim: icount.Shim, seed: int) -> tuple[Text, Text, int]:
    """The plant and the plant neg (as many benches at random sites), the same slips; and the number of benches."""
    rng = random.Random(streams.salted_seed(seed))
    places = [(w, k) for w, base in enumerate(bases) for k in eligible(base, rule, flavour)]
    want = len(places) if flavour == "draw" else min(len(places), round(per_word * len(bases)))
    chosen = set(rng.sample(places, want))
    pool = [(w, k) for w, base in enumerate(bases) for k in anywhere(base, flavour)]
    random_marks = set(rng.sample(pool, min(want, len(pool))))
    spec = control.PlantSpec(phi=0.0, errors=SLIPS, foreign=FOREIGN)
    texts = []
    for marks in (chosen, random_marks):
        srng = random.Random(streams.salted_seed(seed + 1))
        by_word: dict[int, set[int]] = {}
        for w, k in marks:
            by_word.setdefault(w, set()).add(k)
        texts.append(as_text(bases, [scribe((), benched(b.units, by_word.get(w, set()), flavour), shim, spec, srng) for w, b in enumerate(bases)]))
    return texts[0], texts[1], want


def as_text(bases: list[Base], written: list[tuple[str, ...]]) -> Text:
    pages: dict[str, dict[int, list[Word]]] = {}
    for base, units in zip(bases, written):
        word = tuple(Slot((), u[1:-1]) if u.startswith("[") else plain(u) for u in units)
        pages.setdefault(base.page, {}).setdefault(base.line, []).append(word)
    return Text("plant", [(page, [lines[k] for k in sorted(lines)]) for page, lines in pages.items()])


def dealt(text: Text, reading: str, rng: random.Random) -> Text:
    """The text with its benches dealt among the sites of the same page and class (any position)."""
    pages = []
    for page, lines in text.pages:
        where = [(k, n, s) for k, line in enumerate(lines) for n, w in enumerate(line) if w is not None for s in sites_of(w, reading)]
        by_class: dict[str, list] = {}
        for k, n, s in where:
            by_class.setdefault(s.cls, []).append((k, n, s))
        new = [list(line) for line in lines]
        for cls, group in by_class.items():
            labels = [s.bench for _, _, s in group]
            rng.shuffle(labels)
            changes: dict[tuple[int, int], list] = {}
            for (k, n, s), lab in zip(group, labels):
                if lab != s.bench:
                    changes.setdefault((k, n), []).append((s, lab))
            for (k, n), todo in changes.items():
                word = new[k][n]
                for s, lab in sorted(todo, key=lambda x: -x[0].first):
                    current = sites_of(word, reading)
                    site = next((c for c in current if c.first == s.first and c.cls == s.cls), None)
                    if site is None:
                        continue
                    word = as_bench(word, site) if lab else as_plain(word, site, reading)
                new[k][n] = word
        pages.append((page, new))
    return Text(f"{text.name} dealt", pages)


def render(word: Word, reading: str) -> str:
    out = []
    for slot in word:
        if slot.bench:
            out.append(f"[{'|'.join(LETTERS[slot.bench])}]")
        else:
            out.append("|".join("".join(a) for a in slot.alts) if len(slot.alts) > 1 else ".".join(slot.alts[0]))
    return ".".join(out)


def show_placement(placement, site_units: tuple[int, int], reading: str) -> str:
    starts = split(placement) + [len(placement.reading)]
    parts = []
    for k, piece in enumerate(placement.pieces):
        units = list(placement.reading[starts[k] : starts[k + 1]])
        for u in range(starts[k], starts[k + 1]):
            if site_units[0] <= u < site_units[1]:
                units[u - starts[k]] = f"<{units[u - starts[k]]}>"
        parts.append(f"ring {piece.ring}: {'.'.join(units)} ({piece.describe()})")
    return " | ".join(parts)


def examples(name: str, data: Sites, reading: str) -> list[str]:
    out = [f"  {name} ({reading}): bench in <> as read on the wheel; pieces in order with their ring; ring before = previous word's last piece"]
    for word, placement, previous, site, (hit_any, hit_24) in data.examples:
        starts = starts_of(word, reading)
        units = (starts[site.first], starts[site.last])
        before = previous.pieces[-1].ring if previous is not None else "-"
        out.append(f"    {render(word, reading):26} ring before {before}; {show_placement(placement, units, reading)}; switch {'yes' if hit_any else 'no'}, into 2/4 {'yes' if hit_24 else 'no'}")
    return out


def layout_of(text: Text) -> list[tuple[str, list[int]]]:
    return [(page, [len(line) for line in lines]) for page, lines in text.pages]


def probe() -> None:
    """The power probe: hand 2's plants, one replicate, no manuscript number, no registration."""
    started = time.time()
    chain = Chain()
    hand = manuscript_text(sources.pages(hands="2"), "hand 2")
    print(f"  hand 2 benches per word {hand.benches_per_word():.3f}", flush=True)
    shim = icount.Shim([w.readings()[0] for w in sources.pages(hands="2").words() if w.readings()])
    letters = latin17.LatinModel.letters_of(latin17.PLANT_TEXT, 40_000, skip=2000)
    bases = write_base(layout_of(hand), letters, random.Random(streams.salted_seed(SEED + 999)))
    print(f"  base words {len(bases)}, with a ring 4 glyph {sum(len(b.starts) == 2 for b in bases)}  [{time.time() - started:.0f} s]", flush=True)
    for reading, flavour in (("mark", "mark"), ("canon", "draw")):
        for rule in RULES:
            pos, neg, n = plant_texts(bases, rule, flavour, hand.benches_per_word(), shim, SEED + 7)
            for name, text in (("plant", pos), ("plant neg", neg)):
                data = sites_table(text, reading, chain)
                m = measure_for(rule)(data, random.Random(streams.salted_seed(1)))
                print(f"  {reading:5} {rule:3} {name:9} benches written {n}  words {data.words} placed {data.placed}  " + "  ".join(f"{k} {m[k]:.3f}" if isinstance(m[k], float) else f"{k} {m[k]}" for k in SHOW) + f"  [{time.time() - started:.0f} s]", flush=True)


def main() -> None:
    args = parse_args()
    if args.probe:
        probe()
        return
    measure_all(sources.using())


MAIN = ("mark", "24")


def run(setting: sources.Sources) -> result.Result:
    """The battery: z per hand of every reading and rule; the verdict of his precise variant (mark 24)."""
    runs, verdicts, banner = measure_all(setting)
    numbers = []
    for (reading, rule), control_run in runs.items():
        for h in HANDS:
            numbers += [
                result.Number(f"{reading} {rule} z {h}", result.row_value(control_run, f"hand {h}", "z"), "", f"z, lavice na přepnutí ({reading} {rule}), ruka {h}"),
                result.Number(f"{reading} {rule} rate {h}", result.row_value(control_run, f"hand {h}", "rate"), "", f"podíl lavic na přepnutí ({reading} {rule}), ruka {h}"),
            ]

    def zs(key: tuple[str, str], stat: str = "z") -> str:
        return " / ".join(result.czech(result.row_value(runs[key], f"hand {h}", stat)) for h in HANDS)

    failed = [" ".join(key) for key, v in verdicts.items() if v.failed]
    plant_z = result.row_value(runs[MAIN], "plant", "z")
    return result.Result(
        name="bench_switch",
        title="Lavice na přepnutí prstence",
        question="Stojí lavice tam, kde se ve slově mění prstenec kola (obecně, nebo při vstupu na prstenec 2 / 4), víc než nula?",
        sentence=f"Přesná varianta (mark 24) z {zs(MAIN)} (ruce 1 / 2 / 3), obecná (mark any) z {zs(('mark', 'any'))}; podíl lavic na přepnutí {zs(('mark', 'any'), 'rate')} proti nule {zs(('mark', 'any'), 'null mean')}; kanonické čtení any z {zs(('canon', 'any'))}.",
        numbers=tuple(numbers),
        null=f"lavice rozdané mezi místa téže stránky a třídy ({NULL_DRAWS} losů)",
        check=result.Check(not verdicts[MAIN].failed, f"zasazené lavice na přepnutí mají vyjít z ≥ 3 (mark 24 medián z {result.czech(plant_z)}), lavice na náhodných místech a rozdané ne; neprošla u {', '.join(failed) or 'žádné'} ze {len(verdicts)} registrací", (result.Number("mark 24 plant z", plant_z, "", "z zasazeného textu (mark 24)"),), bounds=result.control_bounds(runs[MAIN], ' '.join(MAIN))),
        verdict=result.from_control("control failed" if verdicts[MAIN].failed else verdicts[MAIN].word),
        facts=("I241",),
        reads="jednotky abecedy kola se všemi čteními (lavice jako znak nebo e X e), text odstavců po rukou; f66r v blocích jeho papírového čtení vedle; vedle háček r/s",
        banner=banner,
    )


def measure_all(setting: sources.Sources) -> tuple[dict, dict, str]:
    started = time.time()
    raw = {h: setting.pages(hands=h) for h in HANDS}
    raw_rs = {h: setting.hooked().pages(hands=h) for h in HANDS}
    runs = {(r, u): control.Control(f"bench_switch {r} {u}", rule_of(r, u), measure_for(u), SEED + 10 * READINGS.index(r) + RULES.index(u), None, __file__, alphabet=setting.alphabet, streams="row") for r in READINGS for u in RULES}
    banner = sources.banner(*raw.values())
    first = True
    for run in runs.values():
        print(("" if first else "\n") + run.header(*([banner] if first else [])))
        first = False
    sys.stdout.flush()
    progress = report.Progress(report.job_name(), total=len(HANDS) * (2 + REPLICATES * 2 * (len(READINGS) * len(RULES) + len(READINGS))) + 2, part="bench_switch")

    chain = Chain()
    hands = {h: manuscript_text(t, f"hand {h}") for h, t in raw.items()}
    hands_rs = {h: manuscript_text(t, f"hand {h} rs_hook") for h, t in raw_rs.items()}
    print("\n" + "=" * 110 + "\nTHE TEXT (descriptive)")
    for h in HANDS:
        words = hands[h].words()
        benches = Counter(s.bench for w in words for s in w if s.bench)
        print(f"  hand {h}: {len(words)} words, benches {sum(benches.values())} ({hands[h].benches_per_word():.3f} a word): " + "  ".join(f"{c} {n}" for c, n in sorted(benches.items())))

    print("\n" + "=" * 110 + "\nTHE MANUSCRIPT")
    tables = {}
    for h in HANDS:
        for reading in READINGS:
            tables[(h, reading)] = sites_table(hands[h], reading, chain, keep_examples=10)
            rs = sites_table(hands_rs[h], reading, chain)
            for rule in RULES:
                runs[(reading, rule)].manuscript(f"hand {h}", tables[(h, reading)])
                runs[(reading, rule)].manuscript(f"hand {h} rs_hook", rs, verdict=False)
            d = tables[(h, reading)]
            print(f"  hand {h} {reading}: words {d.words}, placed {d.placed}, benches {d.benches_all}, sites kept {len(d.label)} (benches {int(d.label.sum())})  [{time.time() - started:.0f} s]", flush=True)
            progress.advance(1, f"hand {h} {reading}")
    f66r = f66r_text(setting)
    for reading in READINGS:
        data = sites_table(f66r, reading, chain, keep_examples=4)
        tables[("f66r", reading)] = data
        for rule in RULES:
            runs[(reading, rule)].manuscript("f66r (hand 5, paper blocks)", data, verdict=False)
    progress.advance(1, "f66r")

    letters = latin17.LatinModel.letters_of(latin17.PLANT_TEXT, 40_000, skip=2000)
    for h in HANDS:
        shim = icount.Shim([w.readings()[0] for w in raw[h].words() if w.readings()])
        per_word = hands[h].benches_per_word()
        for k in range(REPLICATES):
            prng = random.Random(streams.salted_seed(SEED * 10 + 100 * int(h) + k))
            start = prng.randrange(len(letters))
            bases = write_base(layout_of(hands[h]), letters[start:] + letters[:start], prng)
            for reading, flavour in (("mark", "mark"), ("canon", "draw")):
                for rule in RULES:
                    pos, neg, n = plant_texts(bases, rule, flavour, per_word, shim, prng.randrange(2**31))
                    runs[(reading, rule)].candidate("plant", f"hand {h} #{k} ({n} benches)", sites_table(pos, reading, chain) if n else EMPTY)
                    runs[(reading, rule)].candidate("plant neg", f"hand {h} #{k}", sites_table(neg, reading, chain) if n else EMPTY)
                    progress.advance(2, f"plants {reading} {rule} hand {h} #{k}")
                deal = sites_table(dealt(hands[h], reading, random.Random(streams.salted_seed(SEED + 500 + 10 * int(h) + k))), reading, chain)
                for rule in RULES:
                    runs[(reading, rule)].candidate("dealt", f"hand {h} #{k}", deal)
                progress.advance(2, f"dealt {reading} hand {h} #{k}")
        print(f"  plants hand {h} [{time.time() - started:.0f} s]", file=sys.stderr, flush=True)

    verdicts = {}
    for key, run in runs.items():
        verdicts[key] = run.verdict()
        print(run.report(verdicts[key]))

    print("\n" + "=" * 110 + "\nEXAMPLES: words on the wheel in the wheel's letters (ch = e.e, a bench with its letter, [s|r|d|y] = sh)")
    for h in HANDS:
        for reading in READINGS:
            for line in examples(f"hand {h}", tables[(h, reading)], reading):
                print(line)
    for reading in READINGS:
        for line in examples("f66r", tables[("f66r", reading)], reading):
            print(line)

    print("\n" + "=" * 110 + "\nDECISION (the rules of the headers)")
    for key, v in verdicts.items():
        words = "  ".join(f"{u.unit}: {u.word}" for u in v.units)
        print(f"  {' '.join(key)}: {'under resolution (checks failed: ' + ', '.join(v.failed) + ')' if v.failed else v.word}  {words}")
    print(f"  [{time.time() - started:.0f} s]")
    progress.finish()
    return runs, verdicts, banner


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--probe", action="store_true", help="the power probe: hand 2's plants, no manuscript number, no registration")
    return parser.parse_args()


if __name__ == "__main__":
    main()
