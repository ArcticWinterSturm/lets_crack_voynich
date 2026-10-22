"""
The sieve of machines, floors 1 and 2 (catalog of conditions 22 Oct 2026, section 7b; RemoteFox: all fixed findings
as conditions at once, machines from a grammar of human operations, the ones that cannot meet them out, the brute
force only over the rest, "from years to days"). A sieve of NECESSARY conditions, not a proof.

Grammar   a program is VSTUP . [0 to 2 of POHYB or UPRAVA] . VYSTUP, and a rule of turning on top (OTOCENI):
            VSTUP   (input ring 1 to 4) x (grain: "item" an item is a cell, "sign" one-sign items only, "unit" a unit
                    inside an item, aiin in daiin) = 12. A cell is a SIGN, not an item (skill rule 5): the items of
                    the same text are one cell, a letter's occurrence starts from any of them; on ring 2 f and p of
                    place 9 are one cell.
            POHYB   the moves of wheel_programs (below above opposite quarter facing next prev twin) = 8, applied to
                    the position before the output.
            VYSTUP  (output ring 1 to 4) x (on the spoke: the item of that ring at the same angle, nearest; above /
                    below: the stretch of the neighbouring ring over that item's arc, wheel_programs proj_*) = 12;
                    crossing the cut 2/3 applies the turn (wheel_programs).
            UPRAVA  applied to the written piece (canonical units): half1 half2 first1-3 last1-3 sign (None when the
                    item is too short, as wheel_programs), cut<X (the units before X) and cut>X (X and after) for 15
                    units X (an item without X is written whole: the scribe cuts where he can), rewrite of the
                    first or last unit by the first unit of the item below or above the output item (RemoteFox's
                    sher -> aiin) = 43. (The catalog counts 66; the 30 cuts and 4 rewrites here, 7b's 26 rewrites by
                    the pair table of rings 1/3 are not built.)
            OTOCENI (driver) x (k 0..16): none, page (a random turn a page), line (page turn + k * line), word (line
                    turn + k * word), letter (line turn + k * letter), prevword (the place of the last unit of the
                    word before on the input ring, + k; the first word of a line a random turn), indicator (a random
                    row sign glued in front of the line, its row place + k * word). The beak alignments of 7b are
                    not built.
          Length 2: 144 programs, 3: 144 * 51 = 7 344, 4: 144 * 51^2 = 374 544 (ordered).
Machine   program + rule + the unit of plain text (axis C: letter, group of 1-3 letters, syllable, word) + the
          scribe: a share F of foreign pieces (an axis, F in [0.14, 0.5]: after every letter's piece the next is a
          null with probability F; a null is a run of as many units as the piece just written out of a random word
          of the manuscript (hands 2+3), as lamac_hruba's --plant-foreign-mode insert), 4 % errors per letter split
          evenly into a wrong letter, a letter left out, the wheel slipped one click for the rest of the word.
          The key: letters of the plain text (data/period, medieval fold, diacritics off) to cells at random,
          injective while there are cells, then the rarest letters share cells.
Text      the shape of hand 2's even pages (bucket stack: pages, words per line, ~5.3 k words); the words in the
          wheel's units, then coarse() of sieve_targets: the same function the targets went through.
Floor 1   static on the program (no key, no text), over all cells x 17 turns: F1w writable share >= 0.5 (a cell
          writes at a turn when any of its items does); F1n at least 4 distinct pieces at turn 0; F1g share of
          pieces with two gallows <= 5 * M19 + 0.05; F1l mean piece length (coarse) <= M22 + 1.5 (a word holds at
          least one piece; M19 and M22 the manuscript's band ends, or the planted machine's own value in the check).
Floor 2   the conditions of floor 2 in sieve_targets.json on ONE generated text: inside the band (lo, hi by the
          direction). Floor-3 conditions (key, language) are computed on the same text and printed as
          information only (one draw cannot cut by them). A value that cannot be computed (M2 without a seam,
          M4 with under 50 line pairs) cuts nothing.
Check     (before the pilot) planted machines from the grammar, RemoteFox's examples among them: one text of the
          machine is the "manuscript" (its own key, language, F), its values the centre, tol of sieve_targets.json
          around it; then DRAWS draws of a new key and language, each written at every F of F_GRID. Two readings of
          F: literal (one F of the grid per draw, F drawn) and axis (the draw passes when the text at ANY F passes:
          F is an axis the sieve scans, not a nuisance). A condition stays in floor 2 when every planted machine
          passes it in >= 95 % of the draws under the axis reading, else it is dropped (printed why); the literal
          reading is printed beside it. Then the conditions kept, jointly at one F. Floor 1 against the planted
          machine's own M19 and M22.
Floor 3   (check3, pilot3) the conditions that hang on the key or the language (M3, M11, M14, M19, M20, M22,
          M27): K = 9 draws, every language once with a fresh key; a machine passes when SOME draw at SOME F of the
          grid has every kept condition of floors 2 and 3 inside the band in ONE text (a necessary condition: the
          true machine has one key, one language, one F). The check estimates P(pass) of each planted machine by
          resampling one of REPS key draws per language; a condition stays when every plant passes >= 95 %, then
          while the joint P(pass) of some plant is under 95 % the condition whose removal raises the lowest joint
          P(pass) most is dropped. The texts' values are cached in sieve_check3_values.json (not in git).
Scribe    (check3axes, pilotaxes; 22 Oct 2026, after floor 3 cut 100 %: q stood first in 98 % of its words in the
          manuscript and in no machine's text) two more axes of the machine, not fixed choices: where a null goes
          (inside: a run of units of a manuscript word inside the cipher word, as before; edge: a run from the start
          of a manuscript word in front of the cipher word or from its end behind it; word: a whole manuscript word
          of its own in the line), and q (none: only from qokar on the wheel or nulls; prefix_o: q before half the
          words starting with o; y_to_qo: y- read as qo- in half of them). Reachability: the share of machines with
          SOME text inside the manuscript's band, per condition and axis; a condition no machine reaches is a hole
          in the grammar (what the mechanism must have), not a cut. (pilotseam) nulls that carry the seam: seamword
          (a whole manuscript word that followed, in a line of hands 2+3, a word with the same last coarse symbol:
          the manuscript's seam table as the source) and nullstate (update: the state of the wheel follows the null
          as any word; skip: a null does not move it, the seam counted over nulls); the first question is the
          joint reachability of M1 and M27x in one text.
Pilot     random machines (all of length 2 and a sample of length 3, a random rule, C and language each), floor 1,
          then floor 2 with the conditions that stayed, F scanned over F_GRID until one passes; the share each
          floor cuts, the conditions that cut most, the survivors by axis; a sub-sample of machines over every unit
          C (does a program + rule pass for ANY C?), and the arithmetic of what is left of the whole grammar.

Run from data/:
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/sieve_grammar.py check > sieve_check_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/sieve_grammar.py pilot > sieve_pilot_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/sieve_grammar.py check3 > sieve_check3_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/sieve_grammar.py pilot3 > sieve_pilot3_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/sieve_grammar.py pilot3 --n 60 --without M20q M20y M20e > sieve_pilot3_noM20_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/sieve_grammar.py check3axes > sieve_check3_axes_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/sieve_grammar.py pilotaxes > sieve_pilot_axes_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/sieve_grammar.py pilotseam > sieve_pilot_seam_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/sieve_grammar.py check3seam > sieve_check3_seam_run.txt
"""

from __future__ import annotations

import re
import sys
import json
import math
import time
import random
import argparse
import dataclasses
import itertools
import statistics
import unicodedata
from pathlib import Path
from collections import Counter
from dataclasses import dataclass
from multiprocessing import Pool

sys.path.insert(0, str(Path(__file__).resolve().parent))
import corpus  # noqa: E402
import metrics  # noqa: E402
import lamac_kolo as kolo  # noqa: E402
import wheel_programs as wp  # noqa: E402
import sieve_targets as st  # noqa: E402
import canon_alphabet as canon  # noqa: E402

TARGETS = Path("sieve_targets.json")
PERIOD = Path("period")
LANGUAGES = ("latin", "castilian", "enhg", "frm", "italianmed", "me", "mhg", "occitan", "oldczech")
LANGUAGE_CHARS = 400_000
RINGS = (1, 2, 3, 4)
GRAINS = ("item", "sign", "unit")
OUT_MODES = ("spoke", "above", "below")
EMIT_OF = {"spoke": "whole", "above": "proj_above", "below": "proj_below"}
SPLIT_UNITS = ("o", "d", "e", "y", "k", "s", "r", "l", "t", "v", "x", "m", "aiin", "ar", "al")
EDITS = ("half1", "half2", "first1", "first2", "first3", "last1", "last2", "last3", "sign") + tuple(f"cut<{x}" for x in SPLIT_UNITS) + tuple(f"cut>{x}" for x in SPLIT_UNITS) + ("rw_first_below", "rw_last_below", "rw_first_above", "rw_last_above")
MIDS = wp.MOVES + EDITS
DRIVERS = ("none", "page", "line", "word", "letter", "prevword", "indicator")
STEPS = 17
UNITS_OF_C = ("letter", "group", "syllable", "word")
NULLS = ("inside", "edge", "word")
SEAM_NULLS = ("inside", "word", "seamword")
NULLSTATES = ("update", "skip")
QS = ("none", "prefix_o", "y_to_qo")
F_RANGE = (0.14, 0.5)
ERRORS = 0.04
ROW_SIGNS = ("o", "l", "d", "r", "v", "x", "k", "m", "f", "t", "y", "e")
FOLD = {"v": "u", "w": "u", "j": "i", "y": "i", "k": "c", "z": "s", "x": "s"}
SYLLABLE = re.compile(r"[^aeiou]*[aeiou]+(?:[^aeiou]+$)?")
DRAWS = 20
F_GRID = (0.14, 0.23, 0.32, 0.41, 0.5)
KEEP = 0.95
SEED = 7
PILOT_L3 = 1000
PILOT_RULES_L2 = 4
GRID_MACHINES = 40
CHUNK = 25

Word = tuple[str, ...]


@dataclass(frozen=True)
class Program:
    vin: tuple[int, str]
    mids: tuple[str, ...]
    vout: tuple[int, str]

    def __str__(self) -> str:
        return f"in{self.vin[0]}{self.vin[1]} {' '.join(self.mids) or '.'} out{self.vout[0]}{self.vout[1]}"

    @property
    def length(self) -> int:
        return 2 + len(self.mids)


@dataclass(frozen=True)
class Machine:
    program: Program
    driver: str
    step: int
    unit: str
    name: str = ""
    null: str = "inside"
    q: str = "none"
    nullstate: str = "update"

    def __str__(self) -> str:
        return f"{self.program} | {self.driver} k{self.step} | {self.unit}" + ("" if (self.null, self.q) == ("inside", "none") else f" | null {self.null} q {self.q}") + ("" if self.nullstate == "update" else f" state {self.nullstate}")


def programs(length: int):
    for vin in itertools.product(RINGS, GRAINS):
        for vout in itertools.product(RINGS, OUT_MODES):
            for mids in itertools.product(MIDS, repeat=length - 2):
                yield Program(vin, mids, vout)


def grammar_size() -> dict[int, int]:
    base = len(RINGS) * len(GRAINS) * len(RINGS) * len(OUT_MODES)
    return {n: base * len(MIDS) ** (n - 2) for n in (2, 3, 4)}


class Device:
    """A program on the wheel: its cells, the piece a position writes at a turn (cached), the places for prevword."""

    def __init__(self, wheel: wp.Wheel, program: Program) -> None:
        self.wheel, self.program = wheel, program
        ring, grain = program.vin
        cells: dict[str, list[tuple[int, int]]] = {}
        for i, (text, _, _) in enumerate(wheel.rings[ring]):
            units = units_of(text)
            if grain == "item":
                keys = [text]
            elif grain == "sign":
                keys = [text] if len(units) == 1 else []
            else:
                keys = list(dict.fromkeys(units))
            for key in keys:
                if ring == 2 and key in ("f", "p"):
                    key = "f|p"
                cells.setdefault(key, []).append((ring, i))
        self.cells = list(cells.values())
        self.cache: dict[tuple[int, int, int], Word | None] = {}
        self.places: dict[str, int] = {}
        for i, (text, _, _) in enumerate(wheel.rings[ring]):
            for u in units_of(text):
                self.places.setdefault(u, round(wheel.mid[ring][i] / kolo.CLICK) % STEPS)

    def piece(self, pos: tuple[int, int], turn: int) -> Word | None:
        key = (pos[0], pos[1], turn)
        if key not in self.cache:
            self.cache[key] = self.compute(pos, turn)
        return self.cache[key]

    def compute(self, pos: tuple[int, int], turn: int) -> Word | None:
        w = self.wheel
        p: tuple[int, int] | None = pos
        for m in self.program.mids:
            if m in wp.MOVES:
                p = w.move(p, m, turn)
                if p is None:
                    return None
        ring, mode = self.program.vout
        r, i = p
        if ring == r:
            out = (r, i)
        else:
            a = w.mid[r][i]
            if r <= 2 < ring:
                a -= turn * kolo.CLICK
            elif ring <= 2 < r:
                a += turn * kolo.CLICK
            out = (ring, w.nearest(ring, a % 360))
        text = w.emit(out, EMIT_OF[mode], turn)
        if not text:
            return None
        units = units_of(text)
        for m in self.program.mids:
            if m not in wp.MOVES:
                units = edit(units, m, w, out, turn)
                if not units:
                    return None
        return units

    def writes(self, cell: int, turn: int) -> Word | None:
        for pos in self.cells[cell]:
            piece = self.piece(pos, turn)
            if piece:
                return piece
        return None

    def static(self) -> dict[str, float]:
        written = total = two = 0
        lengths = []
        for c in range(len(self.cells)):
            for t in range(STEPS):
                total += 1
                piece = self.writes(c, t)
                if piece is None:
                    continue
                written += 1
                cw = st.coarse(piece)
                lengths.append(len(cw))
                two += sum(s in st.GALLOWS_SYMBOLS for s in cw) >= 2
        distinct = len({self.writes(c, 0) for c in range(len(self.cells))} - {None})
        return {"writable": written / total if total else 0.0, "distinct": distinct, "two_gallows": two / written if written else 0.0, "length": statistics.fmean(lengths) if lengths else 0.0, "cells": len(self.cells)}


_UNITS: dict[str, Word] = {}


def units_of(text: str) -> Word:
    if text not in _UNITS:
        _UNITS[text] = st.canonical_units(text)
    return _UNITS[text]


def edit(units: Word, name: str, wheel: wp.Wheel, out: tuple[int, int], turn: int) -> Word | None:
    n = len(units)
    if name == "half1":
        return units[: max(1, n // 2)] if n >= 2 else None
    if name == "half2":
        return units[max(1, n // 2) :] if n >= 2 else None
    if name == "sign":
        return units if n == 1 else None
    if name[:-1] in ("first", "last"):
        k = int(name[-1])
        if n <= k:
            return None
        return units[:k] if name.startswith("first") else units[-k:]
    if name.startswith("cut"):
        x = name[4:]
        if x not in units:
            return units
        i = units.index(x)
        return units[:i] if name[3] == "<" else units[i:]
    if name.startswith("rw_"):
        _, which, where = name.split("_")
        other = wheel.move(out, where, turn)
        if other is None:
            return units
        new = units_of(wheel.rings[other[0]][other[1]][0])
        if not new:
            return units
        return (new[0],) + units[1:] if which == "first" else units[:-1] + (new[0],)
    raise ValueError(name)


def fold_letters(text: str) -> list[str]:
    text = unicodedata.normalize("NFKD", text.lower())
    text = "".join(c for c in text if not unicodedata.combining(c))
    words = re.findall(r"[a-z]+", text)
    return ["".join(FOLD.get(c, c) for c in w) for w in words]


_LANG: dict[str, list[str]] = {}


def language_words(group: str) -> list[str]:
    if group not in _LANG:
        chars = 0
        words: list[str] = []
        for path in sorted(PERIOD.glob(f"{group}_*.txt")):
            text = path.read_text(errors="ignore")[: LANGUAGE_CHARS - chars]
            words.extend(fold_letters(text))
            chars += len(text)
            if chars >= LANGUAGE_CHARS:
                break
        _LANG[group] = [w for w in words if w]
    return _LANG[group]


_SHAPE: list[list[int]] | None = None
_FOREIGN: list[Word] | None = None


def shape() -> list[list[int]]:
    """Words per line of hand 2's even pages (bucket stack)."""
    global _SHAPE
    if _SHAPE is None:
        pages = st.manuscript(metrics.STACKS["bucket"], "2", False)[0::2]
        _SHAPE = [[len(line) for line in page] for page in pages]
    return _SHAPE


def foreign_source() -> list[Word]:
    global _FOREIGN
    if _FOREIGN is None:
        _FOREIGN = [st.canonical_units("".join(w)) for p in corpus.paragraphs(metrics.STACKS["bucket"], hands="23") for line in p for w in line]
        _FOREIGN = [w for w in _FOREIGN if w]
    return _FOREIGN


_SEAM: dict[str, list[Word]] | None = None


def seam_source() -> dict[str, list[Word]]:
    """For the last coarse symbol of a word, the words that follow such a word in a line of the manuscript (hands 2+3)."""
    global _SEAM
    if _SEAM is None:
        _SEAM = {}
        for p in corpus.paragraphs(metrics.STACKS["bucket"], hands="23"):
            for line in p:
                units = [st.canonical_units("".join(w)) for w in line]
                units = [u for u in units if u]
                for a, b in zip(units, units[1:]):
                    _SEAM.setdefault(st.coarse(a)[-1], []).append(b)
    return _SEAM


def plain_chunks(group: str, unit: str, rng: random.Random):
    words = language_words(group)
    i = rng.randrange(len(words))
    while True:
        w = words[i % len(words)]
        i += 1
        if unit == "word":
            yield w
        elif unit == "syllable":
            yield from SYLLABLE.findall(w) or [w]
        elif unit == "letter":
            yield from w
        else:
            j = 0
            while j < len(w):
                g = rng.choices((1, 2, 3), (0.4, 0.4, 0.2))[0]
                yield w[j : j + g]
                j += g


def key_of(device: Device, group: str, rng: random.Random) -> dict[str, int]:
    counts = Counter("".join(language_words(group)[:20000]))
    letters = [c for c, _ in counts.most_common()]
    cells = list(range(len(device.cells)))
    rng.shuffle(cells)
    return {c: cells[i] if i < len(cells) else rng.choice(cells) for i, c in enumerate(letters)}


def generate(device: Device, machine: Machine, group: str, f: float, rng: random.Random, errors: float = ERRORS) -> tuple[list[list[list[Word]]], float]:
    """One text of the machine in the shape of shape(): pages of lines of coarse words; and the share of letters lost."""
    key = key_of(device, group, rng)
    letters = list(key)
    source = foreign_source()
    chunks = plain_chunks(group, machine.unit, rng)
    lost = done = 0
    pages = []
    k = machine.step
    for page_shape in shape():
        page_turn = rng.randrange(STEPS)
        page = []
        for line_no, n_words in enumerate(page_shape):
            line_turn = rng.randrange(STEPS) if machine.driver in ("word", "letter", "prevword") else (page_turn + k * line_no) % STEPS
            indicator = None
            if machine.driver == "indicator":
                indicator = rng.choice(ROW_SIGNS)
                line_turn = row_place(indicator)
            line = []
            letter_no = 0
            prev_last = None
            turn = line_turn
            word_no = -1
            while len(line) < n_words:
                word_no += 1
                if machine.driver == "none":
                    turn = 0
                elif machine.driver == "page":
                    turn = page_turn
                elif machine.driver in ("word", "indicator"):
                    turn = (line_turn + k * word_no) % STEPS
                elif machine.driver == "prevword" and prev_last is not None:
                    place = device.places.get(prev_last)
                    if place is not None:
                        turn = (place + k) % STEPS
                units: list[str] = []
                front: list[str] = []
                back: list[str] = []
                null_words = 0
                slip = 0
                for _ in range(8):
                    chunk = next(chunks)
                    for c in chunk:
                        done += 1
                        if machine.driver == "letter":
                            turn = (line_turn + k * letter_no) % STEPS
                        letter_no += 1
                        roll = rng.random()
                        if roll < errors / 3:
                            continue
                        if roll < 2 * errors / 3:
                            c = rng.choice(letters)
                        elif roll < errors:
                            slip += 1
                        cell = key.get(c)
                        piece = None
                        if cell is not None:
                            positions = device.cells[cell]
                            for pos in rng.sample(positions, len(positions)):
                                piece = device.piece(pos, (turn + slip) % STEPS)
                                if piece:
                                    break
                        if not piece:
                            lost += 1
                            continue
                        units.extend(piece)
                        while rng.random() < f:
                            src = rng.choice(source)
                            n = min(len(piece), len(src))
                            if machine.null == "inside":
                                s = rng.randrange(len(src) - n + 1)
                                units.extend(src[s : s + n])
                            elif machine.null == "edge":
                                if rng.random() < 0.5:
                                    front[:0] = src[:n]
                                else:
                                    back.extend(src[-n:])
                            else:
                                null_words += 1
                    if units:
                        break
                if not units:
                    units = list(rng.choice(source))
                units = front + units + back
                if machine.q == "prefix_o" and units[0] == "o" and rng.random() < 0.5:
                    units.insert(0, "q")
                elif machine.q == "y_to_qo" and units[0] == "y" and rng.random() < 0.5:
                    units[0:1] = ["q", "o"]
                if indicator is not None and word_no == 0:
                    units.insert(0, indicator)
                word = st.coarse(tuple(units))
                prev_last = units[-1]
                line.append(word)
                for _ in range(null_words):
                    if len(line) < n_words:
                        if machine.null == "seamword":
                            null = rng.choice(seam_source().get(line[-1][-1]) or source)
                        else:
                            null = rng.choice(source)
                        line.append(st.coarse(null))
                        if machine.nullstate == "update":
                            prev_last = null[-1]
            page.append(line)
        pages.append(page)
    return pages, lost / done if done else 0.0


def row_place(sign: str) -> int:
    return ROW_SIGNS.index(sign) if sign not in ("t", "y", "e") else {"t": 10, "y": 14, "e": 15}[sign]


def load_targets() -> dict:
    data = json.loads(TARGETS.read_text())
    return {"conditions": data["conditions"], "targets": data["variants"]["plain"]["targets"]}


def floor1(stat: dict[str, float], m19: float, m22: float) -> list[str]:
    fails = []
    if stat["writable"] < 0.5:
        fails.append("F1w")
    if stat["distinct"] < 4:
        fails.append("F1n")
    if stat["two_gallows"] > 5 * m19 + 0.05:
        fails.append("F1g")
    if stat["length"] > m22 + 1.5:
        fails.append("F1l")
    return fails


def inside(value: float, lo: float | None, hi: float | None) -> bool:
    if value != value:
        return True
    return (lo is None or value >= lo) and (hi is None or value <= hi)


def band_around(centre: dict[str, float], targets: dict, conditions: dict, code: str) -> tuple[float | None, float | None]:
    t, d = targets[code], conditions[code]["direction"]
    tol = t["tol"]
    v = centre[code]
    return (v - tol if d in ("range", "min") else None, v + tol if d in ("range", "max") else None)


_WHEEL: wp.Wheel | None = None


def wheel() -> wp.Wheel:
    global _WHEEL
    if _WHEEL is None:
        _WHEEL = wp.Wheel(kolo.load_rings())
    return _WHEEL


def plants() -> list[Machine]:
    """Planted machines from the grammar; the first four are RemoteFox's examples (22 Oct 2026)."""
    P = Program
    return [
        Machine(P((2, "sign"), (), (4, "spoke")), "word", 1, "group", "aiin from ring 4 (row sign in, ring 4 on the spoke)"),
        Machine(P((2, "sign"), ("cut>aiin",), (3, "spoke")), "prevword", 0, "group", "d.aiin cut: ring 3 on the spoke, from aiin on"),
        Machine(P((4, "sign"), (), (2, "spoke")), "line", 1, "group", "in on ring 4, out from the row"),
        Machine(P((1, "item"), ("rw_last_below",), (1, "spoke")), "page", 0, "group", "rewrite of the last unit by the item below"),
        Machine(P((2, "sign"), ("rw_first_above",), (3, "spoke")), "indicator", 2, "group", "rewrite of the first unit by the item above"),
        Machine(P((2, "item"), ("cut<aiin",), (3, "spoke")), "letter", 3, "group", "d of daiin (cut before aiin)"),
        Machine(P((2, "sign"), (), (1, "spoke")), "letter", 1, "letter", "row in, ring 1 out"),
        Machine(P((2, "sign"), ("opposite",), (3, "spoke")), "word", 3, "group", "opposite, ring 3"),
        Machine(P((3, "item"), ("half1",), (3, "spoke")), "none", 0, "syllable", "ring 3 half, no turn"),
        Machine(P((2, "sign"), ("quarter",), (4, "above")), "page", 0, "group", "quarter, stretch above ring 4"),
        Machine(P((1, "sign"), ("next", "last2"), (1, "spoke")), "prevword", 1, "group", "ring 1 next, last two"),
        Machine(P((4, "unit"), ("prev",), (3, "spoke")), "line", 2, "letter", "ring 4 unit, prev, ring 3"),
        Machine(P((2, "sign"), ("first2",), (1, "spoke")), "word", 1, "syllable", "row in, ring 1 first two"),
        Machine(P((3, "unit"), ("below",), (4, "spoke")), "prevword", 2, "group", "ring 3 unit, below, ring 4"),
        Machine(P((4, "sign"), ("opposite", "half2"), (3, "spoke")), "page", 0, "group", "ring 4 opposite, ring 3 half"),
        Machine(P((2, "sign"), ("twin",), (4, "spoke")), "indicator", 1, "letter", "row twin on ring 4"),
        Machine(P((1, "item"), ("facing",), (2, "spoke")), "none", 0, "group", "ring 1 facing, row out"),
        Machine(P((2, "sign"), ("last1",), (1, "spoke")), "line", 1, "syllable", "ring 1 last unit"),
        Machine(P((3, "sign"), (), (2, "above")), "word", 2, "group", "ring 3 sign, stretch of ring 1 over the row item"),
        Machine(P((2, "sign"), ("rw_last_below", "first3"), (1, "spoke")), "prevword", 0, "group", "ring 1 first three, last rewritten"),
        Machine(P((4, "sign"), ("quarter",), (1, "below")), "letter", 5, "group", "ring 4 quarter, stretch below ring 1"),
        Machine(P((2, "unit"), ("cut>d",), (1, "spoke")), "word", 4, "word", "ring 1 from d on, a plain word a word"),
        Machine(P((2, "sign"), (), (3, "below")), "page", 0, "letter", "row in, ring 4 stretch under ring 3"),
    ]


def plant_job(args: tuple[int, int, int | None]) -> dict:
    """
    The planted machine `index`: draw 0 is its 'manuscript' (F uniform in F_RANGE), draws 1.. the sieve's texts, one
    per F of F_GRID with the same key and language (the generator seeded by the draw alone).
    """
    index, draw, fi = args
    machine = plants()[index]
    device = Device(wheel(), machine.program)
    rng = random.Random(SEED * 1000 + index * 100 + draw)
    group = rng.choice(LANGUAGES)
    f = rng.uniform(*F_RANGE) if fi is None else F_GRID[fi]
    pages, lost = generate(device, machine, group, f, rng)
    return {"index": index, "draw": draw, "fi": fi, "group": group, "f": f, "lost": lost, "values": st.measures(pages, rng), "words": sum(len(l) for p in pages for l in p)}


def check(workers: int) -> None:
    conditions_targets = load_targets()
    conditions, targets = conditions_targets["conditions"], conditions_targets["targets"]
    ms = plants()
    print("Check of the sieve: planted machines from the grammar; draw 0 = the machine's own 'manuscript', draws 1..")
    print(f"{DRAWS} = new key and language ({len(LANGUAGES)}), each at every F of {F_GRID}; a condition stays when every machine passes >= {KEEP:.0%}.")
    print("Two readings of F: literal = one F of the grid per draw (F drawn, the brief's wording); axis = the draw passes when")
    print("the text at ANY F of the grid passes (F is an axis the sieve scans, as it would scan any other axis). Floor 2 by axis.")
    print("PREDICTION (written before the numbers): floor 1 passes all plants; of floor 2 the seam M1 and the word")
    print("  length M22 drop (they move with F and language more than the halves of the manuscript), M2 (a ratio of")
    print("  small numbers) drops; M4, M6, M13, M15, M19 stay; M9 stays (one-sided, low bar).")
    wh = wheel()
    for i, m in enumerate(ms):
        print(f"  plant {i:2} {m.name}: {m}  static {fmt(Device(wh, m.program).static())}")
    t0 = time.time()
    jobs = [(i, 0, None) for i in range(len(ms))] + [(i, d, fi) for i in range(len(ms)) for d in range(1, DRAWS + 1) for fi in range(len(F_GRID))]
    with Pool(workers) as pool:
        results = pool.map(plant_job, jobs, chunksize=4)
    print(f"  {len(results)} texts in {time.time() - t0:.0f} s")
    by = {(r["index"], r["draw"], r["fi"]): r for r in results}
    for i in range(len(ms)):
        by[i, 0] = by[i, 0, None]
    floor2 = [c for c, v in conditions.items() if v["floor"] == 2]
    floor3 = [c for c, v in conditions.items() if v["floor"] == 3]
    keep = {}
    print("\n  pass rate per condition and plant (draws 1..N inside the plant's own value +- tol):")
    print("  cond  sem " + " ".join(f"{i:>4}" for i in range(len(ms))) + "   min  verdict")
    literal = {}
    for code in floor2 + floor3:
        rows = {}
        for mode in ("literal", "axis"):
            rates = []
            for i in range(len(ms)):
                centre = by[i, 0]["values"]
                lo, hi = band_around(centre, targets, conditions, code)
                if centre[code] != centre[code]:
                    rates.append(float("nan"))
                    continue
                if mode == "literal":
                    hits = [inside(by[i, d, d % len(F_GRID)]["values"][code], lo, hi) for d in range(1, DRAWS + 1)]
                else:
                    hits = [any(inside(by[i, d, fi]["values"][code], lo, hi) for fi in range(len(F_GRID))) for d in range(1, DRAWS + 1)]
                rates.append(statistics.fmean(hits))
            rows[mode] = rates
        for mode, rates in rows.items():
            finite_rates = [r for r in rates if r == r]
            low = min(finite_rates) if finite_rates else float("nan")
            verdict = "KEEP" if low >= KEEP else f"DROP (plant {rates.index(low)} {low:.0%})"
            (keep if mode == "axis" else literal)[code] = low >= KEEP
            print(f"  {code:5} {mode[:3]} " + " ".join("   ." if r != r else f"{100 * r:4.0f}" for r in rates) + f"  {low:4.0%}  {verdict}  [floor {conditions[code]['floor']}]")
    print(f"\n  literal (F drawn): kept {', '.join(c for c in floor2 if literal.get(c))}")
    joint = []
    kept_axis = [c for c in floor2 if keep.get(c)]
    for i in range(len(ms)):
        centre = by[i, 0]["values"]
        hits = []
        for d in range(1, DRAWS + 1):
            hits.append(any(all(inside(by[i, d, fi]["values"][c], *band_around(centre, targets, conditions, c)) for c in kept_axis if centre[c] == centre[c]) for fi in range(len(F_GRID))))
        joint.append(statistics.fmean(hits))
    print(f"  joint (all kept floor-2 conditions at ONE F of the grid): per plant " + " ".join(f"{100 * j:.0f}" for j in joint) + f"; min {min(joint):.0%}")
    print("\n  floor 1 against the plant's own M19 and M22 (draw 0):")
    f1_ok = True
    for i, m in enumerate(ms):
        stat = Device(wh, m.program).static()
        fails = floor1(stat, by[i, 0]["values"]["M19"], by[i, 0]["values"]["M22"])
        f1_ok &= not fails
        print(f"   plant {i:2}: {'pass' if not fails else 'FAIL ' + ','.join(fails)}  lost letters {by[i, 0]['lost']:.2f}  M22 {by[i, 0]['values']['M22']:.2f}  M19 {by[i, 0]['values']['M19']:.3f}")
    print("\n  values of draw 0 (the plant's 'manuscript') against the manuscript's band, floor 2:")
    for i in range(len(ms)):
        out = [c for c in floor2 if not inside(by[i, 0]["values"][c], targets[c]["lo"], targets[c]["hi"])]
        print(f"   plant {i:2}: outside the manuscript's band: {', '.join(out) or '-'}")
    kept2 = [c for c in floor2 if keep.get(c)]
    print(f"\n  floor 2 kept: {', '.join(kept2)}")
    print(f"  floor 2 dropped: {', '.join(c for c in floor2 if not keep.get(c))}")
    print(f"  floor 3 (info, one draw) that would hold: {', '.join(c for c in floor3 if keep.get(c))}")
    print(f"  floor 1: {'all plants pass' if f1_ok else 'some plant fails (see above)'}")
    Path("sieve_check.json").write_text(json.dumps({"floor2_kept": kept2, "floor1_ok": f1_ok, "keep": keep}, indent=1))


def fmt(stat: dict) -> str:
    return f"writable {stat['writable']:.2f}, distinct {stat['distinct']}, two gallows {stat['two_gallows']:.2f}, length {stat['length']:.2f}, cells {stat['cells']}"


_KEPT: list[str] | None = None


def kept_conditions() -> list[str]:
    global _KEPT
    if _KEPT is None:
        _KEPT = json.loads(Path("sieve_check.json").read_text())["floor2_kept"]
    return _KEPT


def pilot_job(job: tuple) -> dict:
    """Floor 1, then floor 2 at the F of F_GRID in a random order until one passes (the axis reading)."""
    machine, seed, group = job
    rng = random.Random(seed)
    device = Device(wheel(), machine.program)
    stat = device.static()
    out = {"machine": str(machine), "program": str(machine.program), "rule": f"{machine.driver} k{machine.step}", "length": machine.program.length, "vin": machine.program.vin, "vout": machine.program.vout, "driver": machine.driver, "unit": machine.unit, "group": group, "static": stat, "name": machine.name}
    tg = load_targets()["targets"]
    out["floor1"] = floor1(stat, tg["M19"]["hi"], tg["M22"]["hi"])
    if out["floor1"]:
        return out
    t0 = time.time()
    order = list(F_GRID)
    rng.shuffle(order)
    fails_every: set[str] | None = None
    out["texts"] = 0
    out["passed"] = False
    for f in order:
        pages, lost = generate(device, machine, group, f, rng)
        values = st.measures(pages, rng, None if "values" not in out else set(kept_conditions()))
        out["texts"] += 1
        if "values" not in out:
            out["values"], out["f"], out["lost"] = values, f, lost
        fails = {c for c in kept_conditions() if not inside(values[c], tg[c]["lo"], tg[c]["hi"])}
        fails_every = fails if fails_every is None else fails_every & fails
        if not fails:
            out["passed"], out["f_pass"] = True, f
            break
    out["fails"] = sorted(fails_every or ())
    out["seconds"] = time.time() - t0
    return out


def random_machine(program: Program, rng: random.Random, unit: str | None = None) -> Machine:
    driver = rng.choice(DRIVERS)
    step = 0 if driver in ("none", "page") else rng.randrange(STEPS)
    return Machine(program, driver, step, unit or rng.choice(UNITS_OF_C))


def pilot(workers: int, l3: int) -> None:
    rng = random.Random(SEED)
    tg = load_targets()
    conditions, targets = tg["conditions"], tg["targets"]
    kept = kept_conditions()
    floor3 = [c for c, v in conditions.items() if v["floor"] == 3]
    sizes = grammar_size()
    l2 = list(programs(2))
    l3_all = list(programs(3))
    jobs = []
    for p in l2:
        for _ in range(PILOT_RULES_L2):
            jobs.append((random_machine(p, rng), rng.randrange(2**31), rng.choice(LANGUAGES)))
    for p in rng.sample(l3_all, l3):
        jobs.append((random_machine(p, rng), rng.randrange(2**31), rng.choice(LANGUAGES)))
    grid_programs = rng.sample(l2, GRID_MACHINES // 3) + rng.sample(l3_all, GRID_MACHINES - GRID_MACHINES // 3)
    grid = []
    for p in grid_programs:
        m = random_machine(p, rng)
        for c in UNITS_OF_C:
            grid.append((Machine(p, m.driver, m.step, c, "grid"), rng.randrange(2**31), rng.choice(LANGUAGES)))
    print(f"Pilot of the sieve, floors 1 and 2. Grammar: length 2 {sizes[2]}, 3 {sizes[3]}, 4 {sizes[4]} programs;")
    print(f"rules {len(DRIVERS)} drivers x {STEPS} steps. Sample: all {len(l2)} programs of length 2 x {PILOT_RULES_L2} random machines, {l3} of length 3 x 1;")
    print(f"each machine a random rule, unit C and language of {len(LANGUAGES)}; F is scanned over {F_GRID} until one passes (axis reading).")
    print(f"Floor 2 conditions (kept by the check, sieve_check.json): {', '.join(kept)}. Grid: {GRID_MACHINES} machines x all {len(UNITS_OF_C)} units C.")
    print("PREDICTION (written before the numbers): floor 1 cuts 20-40 % (unwritable programs, stretches over empty arcs,")
    print("  long pieces); the floor-2 conditions left by the check are wide and cut under 20 % of the rest; 50-70 % survive.")
    t0 = time.time()
    results = []
    with Pool(workers) as pool:
        for i, r in enumerate(pool.imap_unordered(pilot_job, jobs + grid, chunksize=CHUNK)):
            results.append(r)
            if (i + 1) % 500 == 0:
                print(f"  ... {i + 1}/{len(jobs) + len(grid)} in {time.time() - t0:.0f} s", flush=True)
    seconds = time.time() - t0
    main_results = [r for r in results if r["name"] != "grid"]
    grid_results = [r for r in results if r["name"] == "grid"]
    generated = [r for r in results if "values" in r]
    texts = sum(r.get("texts", 0) for r in results)
    print(f"\n  {len(results)} machines, {texts} texts in {seconds:.0f} s on {workers} workers: {seconds * workers / len(results):.2f} core-s a machine, {seconds * workers / max(1, texts):.2f} core-s a text")

    n = len(main_results)
    f1 = [r for r in main_results if r["floor1"]]
    print(f"\n  FLOOR 1 (static): cuts {len(f1)} of {n} = {len(f1) / n:.1%}")
    reasons = Counter(x for r in f1 for x in r["floor1"])
    only = Counter(r["floor1"][0] for r in f1 if len(r["floor1"]) == 1)
    for code, c in reasons.most_common():
        print(f"    {code}: fails {c} ({c / n:.1%} of all), the only reason in {only[code]}")
    rest = [r for r in main_results if not r["floor1"]]
    passed = [r for r in rest if r["passed"]]
    print(f"\n  FLOOR 2 (one text an F, {len(kept)} conditions, any F of the grid): cuts {len(rest) - len(passed)} of {len(rest)} = {(len(rest) - len(passed)) / max(1, len(rest)):.1%}")
    fails = Counter(c for r in rest if not r["passed"] for c in r["fails"])
    only2 = Counter(r["fails"][0] for r in rest if not r["passed"] and len(r["fails"]) == 1)
    for code, c in fails.most_common():
        print(f"    {code}: fails at every F in {c} ({c / max(1, len(rest)):.1%} of floor-1 survivors), the only reason in {only2[code]}   [{conditions[code]['name']}]")
    for code in kept:
        if code not in fails:
            print(f"    {code}: cuts nothing   [{conditions[code]['name']}]")
    print("\n  floor-3 and dropped conditions on the first text (information only, the manuscript's band; not a cut):")
    for code in [c for c in conditions if c not in kept]:
        vals = [r["values"][code] for r in rest]
        out = sum(not inside(v, targets[code]["lo"], targets[code]["hi"]) for v in vals)
        print(f"    {code:5} [floor {conditions[code]['floor']}]: outside in {out} of {len(rest)} ({out / max(1, len(rest)):.1%})")
    print(f"\n  SURVIVE floors 1+2: {len(passed)} of {n} = {len(passed) / n:.1%}")
    for name, key in (("length", lambda r: r["length"]), ("input", lambda r: f"in{r['vin'][0]}{r['vin'][1]}"), ("output", lambda r: f"out{r['vout'][0]}{r['vout'][1]}"), ("rule", lambda r: r["driver"]), ("unit C", lambda r: r["unit"])):
        groups: dict = {}
        for r in main_results:
            groups.setdefault(key(r), []).append(r.get("passed", False))
        print(f"   by {name}: " + ", ".join(f"{k} {statistics.fmean(v):.0%} (n {len(v)})" for k, v in sorted(groups.items())))
    mids: dict = {}
    for r in main_results:
        if r["length"] == 3:
            mid = r["program"].split()[1]
            kind = "move" if mid in wp.MOVES else mid.split("<")[0].split(">")[0] if mid.startswith("cut") else "rw" if mid.startswith("rw_") else mid
            mids.setdefault(kind, []).append(r.get("passed", False))
    print("   by the middle primitive (length 3): " + ", ".join(f"{k} {statistics.fmean(v):.0%} (n {len(v)})" for k, v in sorted(mids.items())))
    by_length = {L: statistics.fmean(r.get("passed", False) for r in main_results if r["length"] == L) for L in (2, 3)}
    print("\n  values of the kept floor-2 conditions over floor-1 survivors, first text (median, p10, p90) against the band:")
    for code in kept:
        vs = sorted(r["values"][code] for r in rest if r["values"][code] == r["values"][code])
        if vs:
            print(f"    {code:5} median {vs[len(vs) // 2]:.3f}  p10 {vs[len(vs) // 10]:.3f}  p90 {vs[9 * len(vs) // 10]:.3f}   band [{targets[code]['lo']}, {targets[code]['hi']}]")
    print("\n  grid: does a program + rule pass for ANY unit C (F scanned in each)?")
    per_machine: dict = {}
    for r in grid_results:
        per_machine.setdefault((r["program"], r["rule"]), []).append(r.get("passed", False))
    any_pass = statistics.fmean(any(v) for v in per_machine.values())
    one_pass = statistics.fmean(statistics.fmean(v) for v in per_machine.values())
    print(f"    {len(per_machine)} machines x {len(UNITS_OF_C)} units C: one C passes {one_pass:.1%}, any C passes {any_pass:.1%}")
    for c in UNITS_OF_C:
        print(f"    C {c}: {statistics.fmean(r.get('passed', False) for r in grid_results if r['unit'] == c):.0%}")
    estimate(by_length, any_pass, one_pass, sizes)
    survivors = [r["machine"] + f" | F {r['f_pass']:.2f} {r['group']}" for r in passed]
    Path("sieve_pilot_survivors.txt").write_text("\n".join(survivors) + "\n")
    print(f"\n  survivors listed in sieve_pilot_survivors.txt ({len(survivors)})")


def estimate(by_length: dict[int, float], any_pass: float, one_pass: float, sizes: dict[int, int]) -> None:
    rules = 1 + 1 + (len(DRIVERS) - 2) * STEPS
    catalog = 8.8e7
    s4 = by_length[3] * (by_length[3] / by_length[2]) if by_length[2] else by_length[3]
    scale = any_pass / one_pass if one_pass else 1.0
    surv = {2: by_length[2], 3: by_length[3], 4: s4}
    ours = sum(sizes[L] * rules for L in (2, 3, 4))
    left = sum(sizes[L] * rules * min(1.0, surv[L] * scale) for L in (2, 3, 4))
    print("\n  ESTIMATE (arithmetic over the pilot, not a measurement):")
    print(f"    survival by length: 2 {surv[2]:.1%}, 3 {surv[3]:.1%}, 4 {surv[4]:.1%} (4 extrapolated: 3 x (3 / 2)); any unit C scale x{scale:.2f}")
    print(f"    this grammar: {ours:.3g} machines (programs x {rules} rules) -> {left:.3g} after floors 1+2")
    print(f"    the catalog's 8.8e7 at the same survival: {catalog * left / ours:.3g}")
    for label, n in (("this grammar", left), ("catalog", catalog * left / ours)):
        core_s = n * 392
        print(f"    brute force at 392 core-s a machine ({label}): {core_s / 86400:.3g} core-days, {core_s / 86400 / 60:.3g} days of a 60-slot pool")


FLOOR3 = ("M3a", "M3y", "M11", "M14", "M14b", "M19", "M20q", "M20y", "M20e", "M22", "M22cv", "M27h", "M27x", "M27t")
REPS = 4
RESAMPLES = 200
PILOT3 = 150
CHECK3_CACHE = Path("sieve_check3_values.json")
CHECK3_AXES_CACHE = Path("sieve_check3_axes_values.json")
AXIS_REPS = 2
AXIS_PILOT = 300
SEAM_PILOT = 200
AXIS_F = (0.14, 0.32, 0.5)


def check3_job(args: tuple[int, int, int, int | None]) -> dict:
    """Plant `index`, language number `lang` (None-draw = the plant's own 'manuscript'), key draw `rep`, F of the grid."""
    index, lang, rep, fi, axes = args
    machine = (axis_plants() if axes else plants())[index]
    device = Device(wheel(), machine.program)
    rng = random.Random(SEED * 100000 + index * 1000 + lang * 10 + rep)
    pages, _ = generate(device, machine, LANGUAGES[lang], F_GRID[fi], rng)
    return {"index": index, "lang": lang, "rep": rep, "fi": fi, "values": st.measures(pages, rng)}


SEAM_AXES = False


def axis_plants() -> list[Machine]:
    """
    The planted machines with the scribe's axes: plant i gets null NULLS[i % 3] and q QS[(i // 3) % 3]; with
    SEAM_AXES null SEAM_NULLS[i % 3], nullstate NULLSTATES[(i // 3) % 2], q QS[(i // 6) % 3].
    """
    if SEAM_AXES:
        return [dataclasses.replace(m, null=SEAM_NULLS[i % 3], nullstate=NULLSTATES[(i // 3) % 2], q=QS[(i // 6) % 3]) for i, m in enumerate(plants())]
    return [dataclasses.replace(m, null=NULLS[i % 3], q=QS[(i // 3) % 3]) for i, m in enumerate(plants())]


def axis_plant_job(args: tuple[int, int, int | None]) -> dict:
    index, draw, fi = args
    machine = axis_plants()[index]
    device = Device(wheel(), machine.program)
    rng = random.Random(SEED * 1000 + index * 100 + draw)
    group = rng.choice(LANGUAGES)
    pages, _ = generate(device, machine, group, rng.uniform(*F_RANGE), rng)
    return {"index": index, "values": st.measures(pages, rng)}


def check3(workers: int, axes: bool = False) -> None:
    tg = load_targets()
    conditions, targets = tg["conditions"], tg["targets"]
    kept2 = kept_conditions()
    ms = axis_plants() if axes else plants()
    reps = AXIS_REPS if axes else REPS
    cache = Path("sieve_check3_seam_values.json") if SEAM_AXES else CHECK3_AXES_CACHE if axes else CHECK3_CACHE
    if axes:
        print("WITH THE SCRIBE'S AXES: null inside / edge / word, q none / prefix_o / y_to_qo, one combination a plant:")
        for i, m in enumerate(ms):
            print(f"  plant {i:2}: null {m.null}, state {m.nullstate}, q {m.q}  ({m.name})")
    print("Check of floor 3: a machine passes when SOME of K = 9 draws (every language once, a fresh key) at SOME F of")
    print(f"the grid {F_GRID} has the condition inside the band (the planted machine's own value +- tol). Per plant {len(LANGUAGES)} languages x")
    print(f"{reps} key draws x {len(F_GRID)} F; P(pass) by {RESAMPLES} resamples of one key draw per language. A condition stays when every plant")
    print(f"passes >= {KEEP:.0%}. Then jointly: all kept floor-2 and floor-3 conditions in ONE text.")
    print("PREDICTION (written before the numbers): with the plant's own language among the 9 most conditions hold;")
    print("  M19 and M27t (key-heavy) and M21-like counts are the shakiest; most of M3, M11, M14, M22, M27h/x stay.")
    t0 = time.time()
    jobs = [(i, l, r, fi, axes) for i in range(len(ms)) for l in range(len(LANGUAGES)) for r in range(reps) for fi in range(len(F_GRID))]
    if cache.exists():
        cached = json.loads(cache.read_text())
        results, centres = cached["results"], {int(k): v for k, v in cached["centres"].items()}
        print(f"  {len(results) + len(ms)} texts read from {cache}")
    else:
        with Pool(workers) as pool:
            results = pool.map(check3_job, jobs, chunksize=8)
            centres = {r["index"]: r["values"] for r in pool.map(axis_plant_job if axes else plant_job, [(i, 0, None) for i in range(len(ms))])}
        cache.write_text(json.dumps({"results": results, "centres": centres}))
        print(f"  {len(results) + len(ms)} texts in {time.time() - t0:.0f} s (values cached in {cache}, delete after use)")
    by = {(r["index"], r["lang"], r["rep"], r["fi"]): r["values"] for r in results}
    rng = random.Random(SEED)
    picks = [[rng.randrange(reps) for _ in LANGUAGES] for _ in range(RESAMPLES)]

    def p_pass(i: int, codes: list[str]) -> float:
        centre = centres[i]
        bands = {c: band_around(centre, targets, conditions, c) for c in codes if centre[c] == centre[c]}
        ok = {(l, r, fi): all(inside(by[i, l, r, fi][c], *bands[c]) for c in bands) for l in range(len(LANGUAGES)) for r in range(reps) for fi in range(len(F_GRID))}
        return statistics.fmean(any(ok[l, pick[l], fi] for l in range(len(LANGUAGES)) for fi in range(len(F_GRID))) for pick in picks)

    def per_text(i: int, code: str) -> float:
        lo, hi = band_around(centres[i], targets, conditions, code)
        return statistics.fmean(inside(v[code], lo, hi) for (j, *_), v in by.items() if j == i)

    keep3 = []
    print("\n  P(pass) per condition and plant (any of 9 draws x any F); [share of single texts inside]:")
    print("  cond  " + " ".join(f"{i:>4}" for i in range(len(ms))) + "   min  single-text min  verdict")
    for code in FLOOR3:
        rates = [p_pass(i, [code]) for i in range(len(ms))]
        single = [per_text(i, code) for i in range(len(ms))]
        low = min(rates)
        verdict = "KEEP" if low >= KEEP else f"DROP (plant {rates.index(low)} {low:.0%})"
        if low >= KEEP:
            keep3.append(code)
        print(f"  {code:5} " + " ".join(f"{100 * r:4.0f}" for r in rates) + f"  {low:4.0%}  {min(single):6.0%}  {verdict}")
    joint = [p_pass(i, kept2 + keep3) for i in range(len(ms))]
    print(f"\n  joint, floor 2 ({len(kept2)}) + floor 3 kept ({len(keep3)}) in one text: per plant " + " ".join(f"{100 * j:.0f}" for j in joint) + f"; min {min(joint):.0%}")
    while min(joint) < KEEP and keep3:
        worst = max(keep3, key=lambda c: min(p_pass(i, kept2 + [k for k in keep3 if k != c]) for i in range(len(ms))))
        keep3.remove(worst)
        joint = [p_pass(i, kept2 + keep3) for i in range(len(ms))]
        print(f"  joint under {KEEP:.0%}: dropped {worst}; joint now min {min(joint):.0%}")
    print(f"\n  floor 3 kept: {', '.join(keep3)}")
    print(f"  floor 3 dropped: {', '.join(c for c in FLOOR3 if c not in keep3)}")
    Path("sieve_check3_seam.json" if SEAM_AXES else "sieve_check3_axes.json" if axes else "sieve_check3.json").write_text(json.dumps({"floor2_kept": kept2, "floor3_kept": keep3, "joint_min": min(joint)}, indent=1))


def parse_machine(line: str) -> Machine:
    prog, rule, unit = [x.strip() for x in line.split(" | ")[:3]]
    tokens = prog.split()
    vin = (int(tokens[0][2]), tokens[0][3:])
    vout = (int(tokens[-1][3]), tokens[-1][4:])
    mids = tuple(t for t in tokens[1:-1] if t != ".")
    driver, step = rule.split()
    return Machine(Program(vin, mids, vout), driver, int(step[1:]), unit)


def pilot3_job(job: tuple) -> dict:
    """Every language once with a fresh key, F scanned (first the F floor 2 passed at) until one text passes floors 2+3."""
    machine, f_first, seed, without = job
    rng = random.Random(seed)
    device = Device(wheel(), machine.program)
    tg = load_targets()["targets"]
    codes = json.loads(Path("sieve_check3.json").read_text())
    kept = [c for c in codes["floor2_kept"] + codes["floor3_kept"] if c not in without]
    langs = list(LANGUAGES)
    rng.shuffle(langs)
    fs = [f_first] + [f for f in F_GRID if f != f_first]
    fails_every: set[str] | None = None
    texts = 0
    t0 = time.time()
    for group in langs:
        key_seed = rng.randrange(2**31)
        for f in fs:
            pages, _ = generate(device, machine, group, f, random.Random(key_seed))
            values = st.measures(pages, rng, set(kept))
            texts += 1
            fails = {c for c in kept if not inside(values[c], tg[c]["lo"], tg[c]["hi"])}
            fails_every = fails if fails_every is None else fails_every & fails
            if not fails:
                return {"machine": str(machine), "passed": True, "texts": texts, "fails": [], "seconds": time.time() - t0, "group": group, "f": f, "driver": machine.driver, "unit": machine.unit, "length": machine.program.length}
    return {"machine": str(machine), "passed": False, "texts": texts, "fails": sorted(fails_every or ()), "seconds": time.time() - t0, "driver": machine.driver, "unit": machine.unit, "length": machine.program.length}


def pilot3(workers: int, n: int, without: tuple[str, ...] = ()) -> None:
    rng = random.Random(SEED)
    tg = load_targets()
    conditions = tg["conditions"]
    codes = json.loads(Path("sieve_check3.json").read_text())
    codes = {k: [c for c in v if c not in without] if isinstance(v, list) else v for k, v in codes.items()}
    lines = [l for l in Path("sieve_pilot_survivors.txt").read_text().splitlines() if l.strip()]
    sample = rng.sample(lines, min(n, len(lines)))
    jobs = [(parse_machine(l), float(l.split(" | ")[3].split()[1]), rng.randrange(2**31), without) for l in sample]
    if without:
        print(f"WITHOUT {', '.join(without)} (diagnostic: what the other conditions cut)")
    print(f"Pilot of floor 3 over {len(jobs)} of the {len(lines)} machines that passed floors 1+2 (sieve_pilot_survivors.txt).")
    print(f"A machine passes when ONE text (one of {len(LANGUAGES)} languages with a fresh key, one F of {F_GRID}) has every kept")
    print(f"condition inside the manuscript's band: floor 2 {', '.join(codes['floor2_kept'])}; floor 3 {', '.join(codes['floor3_kept'])}.")
    print("PREDICTION (written before the numbers): floor 3 cuts 40-70 % of the survivors, mostly by M22/M19/M20 (pieces too")
    print("  long and gallows-heavy for the manuscript's words) and M27x (too many hapaxes).")
    t0 = time.time()
    results = []
    with Pool(workers) as pool:
        for i, r in enumerate(pool.imap_unordered(pilot3_job, jobs, chunksize=2)):
            results.append(r)
            if (i + 1) % 25 == 0:
                print(f"  ... {i + 1}/{len(jobs)} in {time.time() - t0:.0f} s", flush=True)
    seconds = time.time() - t0
    texts = sum(r["texts"] for r in results)
    passed = [r for r in results if r["passed"]]
    print(f"\n  {len(results)} machines, {texts} texts in {seconds:.0f} s on {workers} workers ({seconds * workers / len(results):.1f} core-s a machine)")
    print(f"\n  FLOOR 3: cuts {len(results) - len(passed)} of {len(results)} = {(len(results) - len(passed)) / len(results):.1%}; passes {len(passed) / len(results):.1%}")
    fails = Counter(c for r in results if not r["passed"] for c in r["fails"])
    only = Counter(r["fails"][0] for r in results if not r["passed"] and len(r["fails"]) == 1)
    for code, c in fails.most_common():
        print(f"    {code}: fails in every text in {c} ({c / len(results):.1%}), the only reason in {only[code]}   [{conditions[code]['name']}]")
    nothing = sum(1 for r in results if not r["passed"] and not r["fails"])
    print(f"    no single condition fails in every text, yet no text passes all at once: {nothing}")
    for name, key in (("rule", lambda r: r["driver"]), ("unit C", lambda r: r["unit"]), ("length", lambda r: r["length"])):
        groups: dict = {}
        for r in results:
            groups.setdefault(key(r), []).append(r["passed"])
        print(f"   by {name}: " + ", ".join(f"{k} {statistics.fmean(v):.0%} (n {len(v)})" for k, v in sorted(groups.items())))
    rate3 = len(passed) / len(results)
    for label, left12 in (("this grammar", 8.37e6), ("catalog", 2.22e7)):
        left = left12 * rate3
        print(f"  ESTIMATE ({label}): {left12:.3g} after floors 1+2 x {rate3:.2f} = {left:.3g}; at 392 core-s a machine {left * 392 / 86400:.3g} core-days = {left * 392 / 86400 / 60:.3g} days of a 60-slot pool")
    if without:
        return
    Path("sieve_pilot3_survivors.txt").write_text("\n".join(f"{r['machine']} | F {r['f']:.2f} {r['group']}" for r in passed) + "\n")
    print(f"\n  survivors listed in sieve_pilot3_survivors.txt ({len(passed)})")


def axis_pilot_job(job: tuple) -> dict:
    """
    Floor 1, then every language once with a fresh key at every F of AXIS_F, all kept conditions of floors 2 and 3
    jointly; a machine passes at the first text inside every band. Every text also notes which conditions (kept
    or not) fall inside the manuscript's band: reachability.
    """
    machine, seed = job
    rng = random.Random(seed)
    device = Device(wheel(), machine.program)
    tg = load_targets()["targets"]
    codes = json.loads(Path("sieve_check3_axes.json").read_text())
    kept = codes["floor2_kept"] + codes["floor3_kept"]
    out = {"machine": str(machine), "length": machine.program.length, "driver": machine.driver, "unit": machine.unit, "null": machine.null, "q": machine.q, "nullstate": machine.nullstate, "passed": False, "reached": [], "texts": 0}
    stat = device.static()
    out["floor1"] = floor1(stat, tg["M19"]["hi"], tg["M22"]["hi"])
    if out["floor1"]:
        return out
    reached: set[str] = set()
    langs = list(LANGUAGES)
    rng.shuffle(langs)
    fails_every: set[str] | None = None
    for group in langs:
        key_seed = rng.randrange(2**31)
        for f in AXIS_F:
            pages, _ = generate(device, machine, group, f, random.Random(key_seed))
            values = st.measures(pages, rng, set(tg))
            out["texts"] += 1
            inside_now = {c for c in tg if inside(values[c], tg[c]["lo"], tg[c]["hi"])}
            reached |= inside_now
            if {"M1", "M27x"} <= inside_now:
                out["joint_m1_m27x"] = True
            fails = set(kept) - inside_now
            fails_every = fails if fails_every is None else fails_every & fails
            if not fails:
                out["passed"], out["at"] = True, f"{group} F {f}"
                out["reached"] = sorted(reached | set(kept))
                return out
    out["reached"] = sorted(reached)
    out["fails"] = sorted(fails_every or ())
    return out


def axis_pilot(workers: int, n: int, seam: bool = False) -> None:
    rng = random.Random(SEED + (2 if seam else 1))
    tg = load_targets()
    conditions, targets = tg["conditions"], tg["targets"]
    codes = json.loads(Path("sieve_check3_axes.json").read_text())
    kept = codes["floor2_kept"] + codes["floor3_kept"]
    l2, l3 = list(programs(2)), list(programs(3))
    jobs = []
    for _ in range(n):
        p = rng.choice(l2) if rng.random() < 0.4 else rng.choice(l3)
        m = random_machine(p, rng)
        if seam:
            jobs.append((dataclasses.replace(m, null=rng.choice(SEAM_NULLS), q=rng.choice(QS), nullstate=rng.choice(NULLSTATES)), rng.randrange(2**31)))
        else:
            jobs.append((dataclasses.replace(m, null=rng.choice(NULLS), q=rng.choice(QS)), rng.randrange(2**31)))
    if seam:
        print(f"NULLS THAT CARRY THE SEAM: null {SEAM_NULLS} (seamword: a manuscript word that followed a word with the same last")
        print(f"symbol), the wheel's state after a null {NULLSTATES} (skip: the null does not move the state). First question: is there a")
        print("machine with M1 (seam) AND M27x (hapaxes) inside the manuscript's band in ONE text?")
    print(f"Pilot with the scribe's axes: {n} random machines (40 % length 2, 60 % length 3), a random rule, unit C, null placement")
    print(f"{NULLS} and q {QS}; floor 1, then {len(LANGUAGES)} languages x F {AXIS_F} until ONE text has every kept condition inside the")
    print(f"manuscript's band (floors 2+3 jointly, sieve_check3_axes.json): {', '.join(kept)}.")
    print("Reachability: per condition, the share of machines with SOME text inside the manuscript's band; 0 = a hole in the grammar.")
    print("PREDICTION (written before the numbers): null 'word' makes M20q and M27x reachable; the seam M1 stays the main cut;")
    print("  5-20 % of the machines pass all floors; prevword and null 'word' pass most.")
    t0 = time.time()
    results = []
    with Pool(workers) as pool:
        for i, r in enumerate(pool.imap_unordered(axis_pilot_job, jobs, chunksize=2)):
            results.append(r)
            if (i + 1) % 50 == 0:
                print(f"  ... {i + 1}/{len(jobs)} in {time.time() - t0:.0f} s", flush=True)
    seconds = time.time() - t0
    texts = sum(r["texts"] for r in results)
    print(f"\n  {len(results)} machines, {texts} texts in {seconds:.0f} s on {workers} workers")
    f1 = [r for r in results if r["floor1"]]
    rest = [r for r in results if not r["floor1"]]
    passed = [r for r in rest if r["passed"]]
    print(f"\n  floor 1 cuts {len(f1)} of {len(results)} = {len(f1) / len(results):.1%}")
    print(f"  floors 2+3 jointly cut {len(rest) - len(passed)} of {len(rest)} = {(len(rest) - len(passed)) / max(1, len(rest)):.1%}; PASS {len(passed)} of {len(results)} = {len(passed) / len(results):.1%}")
    fails = Counter(c for r in rest if not r["passed"] for c in r["fails"])
    only = Counter(r["fails"][0] for r in rest if not r["passed"] and len(r["fails"]) == 1)
    print("  conditions failing in every text of a machine (floor-1 survivors):")
    for code, c in fails.most_common():
        print(f"    {code:5}: {c} ({c / max(1, len(rest)):.1%}), the only reason in {only[code]}   [{conditions[code]['name']}]")
    print("\n  REACHABILITY (share of floor-1 survivors with some text inside the manuscript's band), all and by scribe axis:")
    nulls = SEAM_NULLS if seam else NULLS
    groups = {"all": rest, **{f"null {v}": [r for r in rest if r["null"] == v] for v in nulls}, **{f"q {v}": [r for r in rest if r["q"] == v] for v in QS}}
    if seam:
        groups.update({f"state {v}": [r for r in rest if r["nullstate"] == v] for v in NULLSTATES})
    print("\n  JOINT M1 x M27x (some text with both inside the band), floor-1 survivors:")
    for g, rs in groups.items():
        if rs:
            print(f"    {g:16} {statistics.fmean(r.get('joint_m1_m27x', False) for r in rs):6.1%}  (n {len(rs)})")
    for v in nulls:
        for d in DRIVERS:
            rs = [r for r in rest if r["null"] == v and r["driver"] == d]
            if rs:
                print(f"      null {v:9} rule {d:9} {statistics.fmean(r.get('joint_m1_m27x', False) for r in rs):6.1%}  (n {len(rs)})")
    print("    cond   " + " ".join(f"{g:>14}" for g in groups) + "   kept")
    holes = []
    for code in targets:
        row = [statistics.fmean(code in r["reached"] for r in g) if g else float("nan") for g in groups.values()]
        if row[0] == 0:
            holes.append(code)
        print(f"    {code:6} " + " ".join(f"{100 * x:13.0f}%" for x in row) + f"   {'yes' if code in kept else 'no'}")
    print(f"  conditions NO machine reaches (holes in the grammar): {', '.join(holes) or 'none'}")
    for name, key in (("null", lambda r: r["null"]), ("q", lambda r: r["q"]), ("state", lambda r: r["nullstate"]), ("rule", lambda r: r["driver"]), ("unit C", lambda r: r["unit"]), ("length", lambda r: r["length"])):
        g: dict = {}
        for r in results:
            g.setdefault(key(r), []).append(r["passed"])
        print(f"   pass by {name}: " + ", ".join(f"{k} {statistics.fmean(v):.0%} (n {len(v)})" for k, v in sorted(g.items())))
    p = len(passed) / len(results)
    sizes = grammar_size()
    rules = 2 + (len(DRIVERS) - 2) * STEPS
    progs = sum(sizes.values())
    combos = len(UNITS_OF_C) * len(nulls) * len(QS) * (len(NULLSTATES) if seam else 1)
    print("\n  ESTIMATE (arithmetic, not a measurement): a machine for the brute force = program x rule; it is left when SOME")
    print(f"  of its {combos} scribe settings (C x null x q) passes. Lower bound: the pass rate p of one setting; upper bound min(1, {combos} p).")
    for label, total in (("this grammar", progs * rules), ("catalog", 8.8e7)):
        for bound, share in (("low", p), ("high", min(1.0, combos * p))):
            left = total * share
            print(f"    {label} {total:.3g} x {share:.3f} ({bound}) = {left:.3g} machines; at 392 core-s {left * 392 / 86400 / 60:.3g} days of a 60-slot pool")
    Path("sieve_seam_survivors.txt" if seam else "sieve_axes_survivors.txt").write_text("\n".join(f"{r['machine']} | {r['at']}" for r in passed) + "\n")
    print(f"\n  survivors listed in {'sieve_seam_survivors.txt' if seam else 'sieve_axes_survivors.txt'} ({len(passed)})")


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("what", choices=("check", "pilot", "check3", "pilot3", "check3axes", "pilotaxes", "pilotseam", "check3seam", "static"))
    p.add_argument("--n", type=int, default=PILOT3)
    p.add_argument("--without", nargs="*", default=[], help="pilot3: leave these conditions out (a diagnostic)")
    p.add_argument("--workers", type=int, default=2)
    p.add_argument("--l3", type=int, default=PILOT_L3)
    a = p.parse_args()
    if a.what == "check":
        check(a.workers)
    elif a.what == "pilot":
        pilot(a.workers, a.l3)
    elif a.what == "check3":
        check3(a.workers)
    elif a.what == "check3axes":
        check3(a.workers, axes=True)
    elif a.what == "check3seam":
        global SEAM_AXES
        SEAM_AXES = True
        check3(a.workers, axes=True)
    elif a.what == "pilotseam":
        axis_pilot(a.workers, a.n if a.n != PILOT3 else SEAM_PILOT, seam=True)
    elif a.what == "pilotaxes":
        axis_pilot(a.workers, a.n if a.n != PILOT3 else AXIS_PILOT)
    elif a.what == "pilot3":
        pilot3(a.workers, a.n, tuple(a.without))
    else:
        wh = wheel()
        for m in plants():
            print(m, fmt(Device(wh, m.program).static()))


if __name__ == "__main__":
    main()
