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
          scribe: a share F of foreign pieces (an axis, F in F_RANGE: after every letter's piece the next is a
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
Marker    (check3marker, pilotmarker; RemoteFox 22 Oct 2026: "I don't say it is so, but it can be and we must count
          with it") a unit the wheel never writes: the scribe writes a SETTING MARKER as the first unit of a line
          (line_first), of every word (word_first) or as the last unit of every word (word_last); state = he copies
          the row sign at the current turn (the row item of ring 2 at that place, odd signs of places 9, 12, 13, 16
          included), pseudorandom = he picks a row sign (ROW_SIGNS) and sets the wheel to its row place for the
          marker's scope (the line, then the driver moves on; the word; the next word of the line). Class Setting.
          The conditions: floor 1 is static on the pieces of the wheel, the marker is not a piece: unchanged. Floors
          2 and 3 (M1 ... M27) are counted on the WRITTEN text, marker included, none skipped and none counted apart:
          every target is the manuscript as written, and if the manuscript has markers they are in it at exactly
          these places; leaving them out on the machine's side would need the manuscript cut the same way, and would
          throw away the places where a marker leaves its trace (the seam M1/M2 at word_first and word_last, the
          line's first symbol M6, the line crossing M4, the places of q, y, e M20, word length M22). The marker's own
          statistics against its context are a separate measurement on the manuscript (marker_position.py). The
          readback (sieve_readback.py) reads the marker as the setting: cut off by its place, never read as a letter.
          check3marker: the plants of the seam axes, each twice with one marker combination; pilotmarker: the 200
          machines of pilotseam x every combination, paired with the pilotseam run without a marker.
Alphabet  (axis, RemoteFox 24 Oct 2026: the plain alphabet shrunk to the number of cells) the plain text is folded to
          19 letters (FOLD: a b c d e f g h i l m n o p q r s t u in every language of data/period), but most inputs
          have fewer cells (ring 2 item 16, sign inputs 10 to 17): two letters on one cell and the readback cuts the
          machine by the assumption, not by the manuscript. Values: fold (FOLD alone, the default: every text bit
          for bit as before), merge<n> (MERGES in order until n letters are left: h dropped as Alberti's 20-letter
          alphabet has no H, then q>c, g>c, f>p (one place on the row), b>p, d>t, m>n, l>r, o>u), drop<n> (the
          letters of the language beyond its n commonest, counted as key_of counts them, left out of the text).
          alphabet_name fits merge / drop to a device's cells. The order of the merges and the drop are the agent's.
Span      (axis of VYSTUP, 24 Oct 2026) the output measured from the unit the scribe entered by: out<R><mode>, mode in
          SPAN_MODES = direction x length x end of the item: fw (the unit and the units after it) or bw (the units
          before it and the unit, in the ring's order); 1, 2, 3 units or x (to the end, from the start, of its
          item); at the end of the item stop (write what the item holds), run (on into the next item of the ring,
          round the ring) or fit (write nothing: the scribe takes another item of the cell); fw1 = the unit alone,
          end irrelevant. 15 modes. The anchor is the angle of the entered unit (UnitStream: an item's arc split
          evenly among its units); on the input ring, unmoved, the output starts at that unit itself, on another
          ring at the unit nearest to its angle, the turn applied across the cut 2/3, the quarter automaton's shift
          on top (sieve_axes). Input by unit (or sign) only: a cell's positions are then (ring, item, unit), one a
          unit, so cells of one item write different pieces. Moves carry the item and keep the unit's offset; edits
          apply to what the span writes. Not in OUT_MODES: the programs of l2 / l2x / l2xd and their numbers stay;
          the pool runs the span programs as spaces of their own (sieve_pool l2u: the output on the input ring,
          60 programs; l2uo: on another ring, 180).
          RemoteFox said (24 Oct 2026): a scribe enters the wheel by a unit (aiin in an item of ring 1) and writes
          "from aiin on" ("napiš od aiin dál"), the output measured from the place of that unit, not the whole item.
          The agent added (axes, not fixed choices): how many units (1, 2, 3, to the item's end), the direction (on
          or back to it), what happens at the item's end (stop, run, fit), the output on another ring by the unit's
          angle, the even split of an item's arc among its units, the reading order of a ring = the order of its
          items in the data, a backward span written in the ring's order (written reversed: not built).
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
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/sieve_grammar.py check3marker > sieve_check3_marker_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/sieve_grammar.py pilotmarker > sieve_pilot_marker_run.txt
"""

from __future__ import annotations

import re
import sys
import json
import math
import time
import random
import argparse
import contextlib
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
import sieve_data  # noqa: E402
import canon_alphabet as canon  # noqa: E402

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
MARKERS = ("none", "line_first", "word_first", "word_last")
MARKER_MODES = ("state", "pseudorandom")
MARKER_COMBOS = tuple((m, mode) for m in MARKERS[1:] for mode in MARKER_MODES)
ERRORS = 0.04
ROW_SIGNS = ("o", "l", "d", "r", "v", "x", "k", "m", "f", "t", "y", "e")
FOLD = {"v": "u", "w": "u", "j": "i", "y": "i", "k": "c", "z": "s", "x": "s"}
FOLD_LETTERS = 19
MERGES = (("h", ""), ("q", "c"), ("g", "c"), ("f", "p"), ("b", "p"), ("d", "t"), ("m", "n"), ("l", "r"), ("o", "u"))
ALPHABET_MODES = ("fold", "merge", "drop")
SPAN_ENDS = ("stop", "run", "fit")
SPAN_MODES = ("fw1",) + tuple(f"fw{n}{e}" for n in (2, 3) for e in SPAN_ENDS) + ("fwx",) + tuple(f"bw{n}{e}" for n in (2, 3) for e in SPAN_ENDS) + ("bwx",)
SPAN_GRAINS = ("unit", "sign")
SPAN = re.compile(r"(fw|bw)([123x])(stop|run|fit)?")
SYLLABLE = re.compile(r"[^aeiou]*[aeiou]+(?:[^aeiou]+$)?")
DRAWS = 20
# F is the share of FOREIGN pieces (a null after a letter's piece with probability F: exactly F of the pieces under
# inside nulls, more under null words). The best programs write 0.11 to 0.18 of the manuscript's pieces (FAKTA I140),
# so 0.82 to 0.89 are foreign; until 25 Oct 2026 the grid stopped at 0.5, the written share 0.14 taken for the
# foreign one. 0.14, 0.32 and 0.5 stay from the old grid for comparison. sieve_axes.AXIS_F is this grid.
F_GRID = (0.14, 0.32, 0.5, 0.7, 0.82, 0.89)
F_RANGE = (F_GRID[0], F_GRID[-1])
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
    marker: str = "none"
    marker_mode: str = "state"

    def __str__(self) -> str:
        return f"{self.program} | {self.driver} k{self.step} | {self.unit}" + ("" if (self.null, self.q) == ("inside", "none") else f" | null {self.null} q {self.q}") + ("" if self.nullstate == "update" else f" state {self.nullstate}") + ("" if self.marker == "none" else f" marker {self.marker} {self.marker_mode}")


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
        self.span = span_of(program.vout[1])
        if self.span is not None and grain not in SPAN_GRAINS:
            raise ValueError(f"{program}: an output from the unit entered needs an input by {' or '.join(SPAN_GRAINS)}")
        cells: dict[str, list[tuple[int, ...]]] = {}
        for i, (text, _, _) in enumerate(wheel.rings[ring]):
            units = units_of(text)
            if self.span is not None:
                keys = list(enumerate(units)) if grain == "unit" else [(0, text)] if len(units) == 1 else []
                for j, key in keys:
                    if ring == 2 and key in ("f", "p"):
                        key = "f|p"
                    cells.setdefault(key, []).append((ring, i, j))
                continue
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

    def piece(self, pos: tuple[int, ...], turn: int) -> Word | None:
        key = (*pos, turn)
        if key not in self.cache:
            self.cache[key] = self.compute(pos, turn)
        return self.cache[key]

    def compute(self, pos: tuple[int, ...], turn: int) -> Word | None:
        if self.span is not None:
            return self.compute_span(pos, turn)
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

    def compute_span(self, pos: tuple[int, int, int], turn: int, quarter_shift=None) -> Word | None:
        """
        The output measured from the unit entered (Span): the anchor is the angle of unit j of the input item; the
        moves carry the item and keep the unit's offset from the item's middle; crossing the cut 2/3 applies the
        turn (as compute); quarter_shift(item) is the angle the quarter automaton moves the output by (sieve_axes).
        On the input ring, unmoved and unshifted, the output starts at the entered unit itself; else at the unit of
        the output ring nearest to the anchor. The edits apply to what the span writes.
        """
        w = self.wheel
        r, i, j = pos
        offset = unit_stream(w, r).angle_of(i, j) - w.mid[r][i]
        p: tuple[int, int] | None = (r, i)
        for m in self.program.mids:
            if m in wp.MOVES:
                p = w.move(p, m, turn)
                if p is None:
                    return None
        ring, mode = self.program.vout
        r2, i2 = p
        shift = quarter_shift(p) if quarter_shift is not None else 0.0
        frame = 0.0
        if r2 <= 2 < ring:
            frame = -turn * kolo.CLICK
        elif ring <= 2 < r2:
            frame = turn * kolo.CLICK
        stream = unit_stream(w, ring)
        if ring == r and p == (r, i) and not shift:
            k = stream.at[i, j]
        else:
            k = stream.nearest((w.mid[r2][i2] + offset + frame + shift) % 360)
        units = stream.take(k, mode)
        if not units:
            return None
        out = (ring, stream.item[k])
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
BENCH = "ee"


def units_of(text: str) -> Word:
    if text not in _UNITS:
        _UNITS[text] = st.canonical_units(text, BENCH)
    return _UNITS[text]


def span_of(mode: str) -> tuple[str, int | None, str] | None:
    """'fw2run' -> ('fw', 2, 'run'); 'bwx' -> ('bw', None, 'stop'); an output mode that is not a span -> None."""
    m = SPAN.fullmatch(mode)
    if m is None:
        return None
    direction, n, end = m.groups()
    return direction, None if n == "x" else int(n), end or "stop"


class UnitStream:
    """
    The units of one ring in the ring's order (the order of its items, each read left to right), with the item and
    the angle of every unit: the item's arc split evenly among its units (glyph widths are not in the data). Under
    the bench reading in force (units_of).
    """

    def __init__(self, wheel: wp.Wheel, ring: int) -> None:
        self.units: list[str] = []
        self.item: list[int] = []
        self.angle: list[float] = []
        self.lo: list[int] = []
        self.hi: list[int] = []
        self.at: dict[tuple[int, int], int] = {}
        for i, (text, s, e) in enumerate(wheel.rings[ring]):
            units = units_of(text)
            start, arc = len(self.units), (e - s) % 360
            for j, u in enumerate(units):
                self.at[i, j] = len(self.units)
                self.units.append(u)
                self.item.append(i)
                self.angle.append((s + arc * (j + 0.5) / len(units)) % 360)
                self.lo.append(start)
                self.hi.append(start + len(units))
        self.near: dict[float, int] = {}

    def angle_of(self, i: int, j: int) -> float:
        return self.angle[self.at[i, j]]

    def nearest(self, angle: float) -> int:
        key = round(angle, 9)
        if key not in self.near:
            self.near[key] = min(range(len(self.units)), key=lambda k: min((angle - self.angle[k]) % 360, (self.angle[k] - angle) % 360))
        return self.near[key]

    def take(self, k: int, mode: str) -> Word | None:
        """
        From unit k: forward (fw) the unit and the ones after it, backward (bw) the ones before it and the unit, in
        the ring's order; n units, or x = to the end (from the start) of its item. At the item's end: stop writes
        what the item holds, run goes on into the next item of the ring (round the ring), fit writes nothing when
        the item holds fewer than n (the scribe takes another item of the cell).
        """
        direction, n, end = span_of(mode)
        lo, hi = self.lo[k], self.hi[k]
        if n is None:
            return tuple(self.units[k:hi]) if direction == "fw" else tuple(self.units[lo : k + 1])
        if end == "run":
            first = k if direction == "fw" else k - n + 1
            return tuple(self.units[(first + t) % len(self.units)] for t in range(n))
        got = self.units[k : min(hi, k + n)] if direction == "fw" else self.units[max(lo, k - n + 1) : k + 1]
        if len(got) < n and end == "fit":
            return None
        return tuple(got)


def unit_stream(wheel: wp.Wheel, ring: int) -> UnitStream:
    streams = wheel.__dict__.setdefault("_unit_streams", {})
    key = (BENCH, ring)
    if key not in streams:
        streams[key] = UnitStream(wheel, ring)
    return streams[key]


@contextlib.contextmanager
def bench_reading(bench: str):
    """
    The machine's side read with the bare bench as `bench` (sieve_targets.BENCHES) inside the block: the wheel's
    pieces (units_of) and the nulls drawn from the manuscript (foreign_source, seam_source); the caches are dropped
    on entry and on exit. A Device built before the block keeps its pieces: build a fresh one inside. Only for the
    check (sieve_pool check: the plant's own text with the bench read as e); a run reads the canon, e e.
    """
    global BENCH, _FOREIGN, _SEAM
    if bench not in st.BENCHES:
        raise ValueError(f"bench reads as one of {st.BENCHES}, not {bench!r}")
    before = BENCH
    BENCH = bench
    _UNITS.clear()
    _FOREIGN = _SEAM = None
    try:
        yield
    finally:
        BENCH = before
        _UNITS.clear()
        _FOREIGN = _SEAM = None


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


def alphabet_name(mode: str, cells: int) -> str:
    """fold stays fold; merge / drop fitted to `cells` (never below FOLD_LETTERS - len(MERGES)): 'merge16'."""
    if mode == "fold":
        return "fold"
    if mode not in ALPHABET_MODES:
        raise ValueError(f"alphabet {mode!r}: one of {ALPHABET_MODES}")
    return f"{mode}{max(FOLD_LETTERS - len(MERGES), min(FOLD_LETTERS, cells))}"


_REDUCED: dict[tuple[str, str], list[str]] = {}


def alphabet_words(group: str, alphabet: str = "fold") -> list[str]:
    """
    language_words in the alphabet `alphabet` ('fold', 'merge<n>', 'drop<n>'); fold is language_words itself (the
    same list object). A word left without letters is left out.
    """
    if alphabet == "fold":
        return language_words(group)
    if (group, alphabet) not in _REDUCED:
        mode, n = re.fullmatch(r"(merge|drop)(\d+)", alphabet).groups()
        words = language_words(group)
        if mode == "merge":
            table = str.maketrans(dict(MERGES[: FOLD_LETTERS - int(n)]))
        else:
            ranked = [c for c, _ in Counter("".join(words[:20000])).most_common()]
            table = str.maketrans({c: "" for c in ranked[int(n) :]})
        _REDUCED[group, alphabet] = [x for x in (w.translate(table) for w in words) if x]
    return _REDUCED[group, alphabet]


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
        _FOREIGN = [st.canonical_units("".join(w), BENCH) for p in corpus.paragraphs(metrics.STACKS["bucket"], hands="23") for line in p for w in line]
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
                units = [st.canonical_units("".join(w), BENCH) for w in line]
                units = [u for u in units if u]
                for a, b in zip(units, units[1:]):
                    _SEAM.setdefault(st.coarse(a)[-1], []).append(b)
    return _SEAM


def plain_chunks(group: str, unit: str, rng: random.Random, alphabet: str = "fold"):
    words = alphabet_words(group, alphabet)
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


def key_of(device: Device, group: str, rng: random.Random, alphabet: str = "fold") -> dict[str, int]:
    counts = Counter("".join(alphabet_words(group, alphabet)[:20000]))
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
    for page_shape in shape():
        page_turn = rng.randrange(STEPS)
        page = []
        for line_no, n_words in enumerate(page_shape):
            setting = Setting(device, machine, rng, page_turn, line_no)
            line = []
            while len(line) < n_words:
                marks_front = setting.start_word()
                units: list[str] = []
                front: list[str] = []
                back: list[str] = []
                null_words = 0
                slip = 0
                for _ in range(8):
                    chunk = next(chunks)
                    for c in chunk:
                        done += 1
                        turn = setting.current()
                        setting.advance()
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
                marks_back = setting.end_word(units[-1])
                word = st.coarse(tuple(marks_front + units + marks_back))
                line.append(word)
                for _ in range(null_words):
                    if len(line) < n_words:
                        if machine.null == "seamword":
                            null = rng.choice(seam_source().get(line[-1][-1]) or source)
                        else:
                            null = rng.choice(source)
                        line.append(st.coarse(null))
                        if machine.nullstate == "update":
                            setting.prev_last = null[-1]
            page.append(line)
        pages.append(page)
    return pages, lost / done if done else 0.0


def row_place(sign: str) -> int:
    return ROW_SIGNS.index(sign) if sign not in ("t", "y", "e") else {"t": 10, "y": 14, "e": 15}[sign]


def row_sign(place: int) -> list[str]:
    """The units of the row item at `place` (ring 2, items 0-16): what a scribe copies as the setting."""
    return list(units_of(wheel().rings[2][place % STEPS][0]))


class Setting:
    """
    The wheel's turn as the scribe keeps it through one line, by the machine's rule (driver) and the marker axis.
    A pseudorandom marker is a row sign the scribe picks; the wheel is set to its row place for the marker's scope
    (line_first: the line, then the driver moves on from there; word_first: the word; word_last: the next word of
    the line). A state marker copies the row sign at the current turn (word_last: the turn after the word, the next
    letter's turn under the letter driver) and changes nothing. The rng is drawn in the old order when the marker
    is none, so old seeds give the old texts.
    """

    def __init__(self, device: Device, machine: Machine, rng: random.Random, page_turn: int, line_no: int) -> None:
        self.device, self.machine, self.rng, self.page_turn = device, machine, rng, page_turn
        self.pseudo = machine.marker_mode == "pseudorandom"
        k = machine.step
        self.line_turn = rng.randrange(STEPS) if machine.driver in ("word", "letter", "prevword") else (page_turn + k * line_no) % STEPS
        self.indicator = None
        if machine.driver == "indicator":
            self.indicator = rng.choice(ROW_SIGNS)
            self.line_turn = row_place(self.indicator)
        self.line_marker = None
        if machine.marker == "line_first" and self.pseudo:
            self.line_marker = rng.choice(ROW_SIGNS)
            self.line_turn = row_place(self.line_marker)
        self.turn = self.line_turn
        self.letter_base, self.letter_no = self.line_turn, 0
        self.forced: int | None = None
        self.prev_last: str | None = None
        self.word_no = -1

    def start_word(self) -> list[str]:
        """Set the turn for the next word; the units glued in front of it (indicator, marker)."""
        m, k = self.machine, self.machine.step
        self.word_no += 1
        sign = None
        if self.forced is not None:
            self.reset(self.forced)
            self.forced = None
        elif m.marker == "word_first" and self.pseudo:
            sign = self.rng.choice(ROW_SIGNS)
            self.reset(row_place(sign))
        elif m.driver == "none":
            self.turn = self.line_turn if self.line_marker else 0
        elif m.driver == "page":
            self.turn = self.line_turn if self.line_marker else self.page_turn
        elif m.driver in ("word", "indicator"):
            self.turn = (self.line_turn + k * self.word_no) % STEPS
        elif m.driver == "prevword" and self.prev_last is not None:
            place = self.device.places.get(self.prev_last)
            if place is not None:
                self.turn = (place + k) % STEPS
        front: list[str] = []
        if self.indicator is not None and self.word_no == 0:
            front.append(self.indicator)
        if m.marker == "line_first" and self.word_no == 0:
            front += [self.line_marker] if self.pseudo else row_sign(self.current())
        if m.marker == "word_first":
            front += [sign] if self.pseudo else row_sign(self.current())
        return front

    def reset(self, turn: int) -> None:
        self.turn = self.letter_base = turn
        self.letter_no = 0

    def current(self) -> int:
        """The turn of the next letter."""
        if self.machine.driver == "letter":
            return (self.letter_base + self.machine.step * self.letter_no) % STEPS
        return self.turn

    def advance(self) -> None:
        self.letter_no += 1

    def end_word(self, last_unit: str) -> list[str]:
        """The machine wrote `last_unit` last; the units glued behind the word (marker)."""
        self.prev_last = last_unit
        if self.machine.marker != "word_last":
            return []
        if not self.pseudo:
            return row_sign(self.current())
        sign = self.rng.choice(ROW_SIGNS)
        self.forced = row_place(sign)
        return [sign]


def load_targets() -> dict:
    data = sieve_data.load("sieve_targets")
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
    sieve_data.put("sieve_check", {"floor2_kept": kept2, "floor1_ok": f1_ok, "keep": keep})


def fmt(stat: dict) -> str:
    return f"writable {stat['writable']:.2f}, distinct {stat['distinct']}, two gallows {stat['two_gallows']:.2f}, length {stat['length']:.2f}, cells {stat['cells']}"


_KEPT: list[str] | None = None


def kept_conditions() -> list[str]:
    global _KEPT
    if _KEPT is None:
        _KEPT = sieve_data.load("sieve_check")["floor2_kept"]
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
    sieve_data.put("sieve_pilot_survivors", list(survivors))
    print(f"\n  survivors listed in scripts/sieve_pilot_survivors.json ({len(survivors)})")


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
MARKER_AXES = False


def axis_plants() -> list[Machine]:
    """
    The planted machines with the scribe's axes: plant i gets null NULLS[i % 3] and q QS[(i // 3) % 3]; with
    SEAM_AXES null SEAM_NULLS[i % 3], nullstate NULLSTATES[(i // 3) % 2], q QS[(i // 6) % 3]; with MARKER_AXES the
    seam axes and, twice over, the marker combination MARKER_COMBOS[(i + shift) % 6] for shift 0 and 3.
    """
    if MARKER_AXES:
        base = [dataclasses.replace(m, null=SEAM_NULLS[i % 3], nullstate=NULLSTATES[(i // 3) % 2], q=QS[(i // 6) % 3]) for i, m in enumerate(plants())]
        combos = [MARKER_COMBOS[(i + shift) % len(MARKER_COMBOS)] for shift in (0, 3) for i in range(len(base))]
        return [dataclasses.replace(base[j % len(base)], marker=mk, marker_mode=mode) for j, (mk, mode) in enumerate(combos)]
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
    cache = Path("sieve_check3_marker_values.json") if MARKER_AXES else Path("sieve_check3_seam_values.json") if SEAM_AXES else CHECK3_AXES_CACHE if axes else CHECK3_CACHE
    if MARKER_AXES:
        print("WITH THE MARKER AXIS: every plant of the seam axes twice, each time with one marker combination (marker x mode);")
        print("  a marker is not written by the wheel: state = the row sign at the current turn, pseudorandom = a row sign the")
        print("  scribe picks and sets the wheel by. Every condition is measured on the written text, marker included, as the")
        print("  manuscript's targets are (sieve_grammar docstring, Marker).")
        print("PREDICTION (written before the numbers): the marker is part of the plant's own centre, so most conditions hold as")
        print("  before (>= 95 %); the seam M1/M2 of word_first and word_last pseudorandom plants is the shakiest (a free sign at")
        print("  the seam makes M1 small and M2 a ratio of small numbers).")
    if axes:
        print("WITH THE SCRIBE'S AXES: null inside / edge / word, q none / prefix_o / y_to_qo, one combination a plant:")
        for i, m in enumerate(ms):
            print(f"  plant {i:2}: null {m.null}, state {m.nullstate}, q {m.q}" + ("" if m.marker == "none" else f", marker {m.marker} {m.marker_mode}") + f"  ({m.name})")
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
    if MARKER_AXES:
        old_codes = sieve_data.load("sieve_check3_axes")
        old_kept = old_codes["floor2_kept"] + old_codes["floor3_kept"]
        joint_old = [p_pass(i, old_kept) for i in range(len(ms))]
        print(f"\n  joint with the kept set of the last pilots (sieve_check3_axes.json, {len(old_kept)} conditions): min {min(joint_old):.0%}, plants under {KEEP:.0%}: {sum(j < KEEP for j in joint_old)} of {len(ms)}")
        for combo in MARKER_COMBOS:
            js = [j for j, m in zip(joint_old, ms) if (m.marker, m.marker_mode) == combo]
            print(f"    {combo[0]:10} {combo[1]:12} plants {len(js):2}  joint min {min(js):4.0%}  mean {statistics.fmean(js):4.0%}")
        for i, (j, m) in enumerate(zip(joint_old, ms)):
            if j < KEEP:
                print(f"    plant {i:2} under {KEEP:.0%}: {j:4.0%}  {m}{'  [constant marker]' if constant_marker(m) else ''}")
        rest = [j for j, m in zip(joint_old, ms) if not constant_marker(m)]
        print(f"  POST HOC (after seeing the plants above): without the constant-marker plants (a state marker of a word under a")
        print(f"  driver that holds the turn over the line or page, none / page / line: the same sign before or after every word,")
        print(f"  a fixed prefix, no setting) joint min {min(rest):.0%} over {len(rest)} plants, under {KEEP:.0%}: {sum(j < KEEP for j in rest)}")
        sieve_data.put("sieve_check3_marker", {"floor2_kept": kept2, "floor3_kept": keep3, "joint_min": min(joint), "joint_min_old_kept": min(joint_old)})
        return
    sieve_data.put("sieve_check3_seam" if SEAM_AXES else "sieve_check3_axes" if axes else "sieve_check3", {"floor2_kept": kept2, "floor3_kept": keep3, "joint_min": min(joint)})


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
    codes = sieve_data.load("sieve_check3")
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
    codes = sieve_data.load("sieve_check3")
    codes = {k: [c for c in v if c not in without] if isinstance(v, list) else v for k, v in codes.items()}
    lines = [l for l in sieve_data.load("sieve_pilot_survivors") if l.strip()]
    sample = rng.sample(lines, min(n, len(lines)))
    jobs = [(parse_machine(l), float(l.split(" | ")[3].split()[1]), rng.randrange(2**31), without) for l in sample]
    if without:
        print(f"WITHOUT {', '.join(without)} (diagnostic: what the other conditions cut)")
    print(f"Pilot of floor 3 over {len(jobs)} of the {len(lines)} machines that passed floors 1+2 (scripts/sieve_pilot_survivors.json).")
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
    codes = sieve_data.load("sieve_check3_axes")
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
    codes = sieve_data.load("sieve_check3_axes")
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
    lines = [f"{r['machine']} | {r['at']}" for r in passed]
    if seam:
        sieve_data.put("sieve_seam_survivors", lines)
    else:
        Path("sieve_axes_survivors.txt").write_text("\n".join(lines) + "\n")
    print(f"\n  survivors listed in {'sieve_seam_survivors.txt' if seam else 'sieve_axes_survivors.txt'} ({len(passed)})")


def constant_marker(machine: Machine) -> bool:
    """A state marker of a word under a driver that holds the turn over a line or page: the same sign at every word."""
    return machine.marker in ("word_first", "word_last") and machine.marker_mode == "state" and machine.driver in ("none", "page", "line")


def marker_pilot_machines() -> list[tuple[Machine, int]]:
    """The 200 machines of pilotseam, rebuilt from its seed in its order (as sieve_readback.seam_pilot_machines)."""
    rng = random.Random(SEED + 2)
    l2, l3 = list(programs(2)), list(programs(3))
    out = []
    for _ in range(SEAM_PILOT):
        p = rng.choice(l2) if rng.random() < 0.4 else rng.choice(l3)
        m = random_machine(p, rng)
        m = dataclasses.replace(m, null=rng.choice(SEAM_NULLS), q=rng.choice(QS), nullstate=rng.choice(NULLSTATES))
        out.append((m, rng.randrange(2**31)))
    return out


def marker_pilot(workers: int, part: tuple[int, int] = (0, 1)) -> None:
    """
    The 200 machines of pilotseam, each with every marker combination (paired: the same machine, seed and floor
    1); floors 2+3 jointly by axis_pilot_job. Without a marker the machines are the pilotseam run itself
    (scripts/sieve_seam_survivors.json, rebuilt texts identical: Setting draws the rng in the old order). With part k/n
    only every n-th job from k (a piece for the pool); the results go to stdout as one compact JSON line
    (MARKER_RESULTS, compact_marker_results: a machine as its index in marker_pilot_machines and MARKER_COMBOS, under
    MARKER_LINE_LIMIT, since a try's output is cut at 40 kB), pilotmarkermerge puts the pieces together.
    """
    base = marker_pilot_machines()
    jobs = [(dataclasses.replace(m, marker=mk, marker_mode=mode), seed) for m, seed in base for mk, mode in MARKER_COMBOS]
    skipped = [j for j in jobs if constant_marker(j[0])]
    jobs = [j for j in jobs if not constant_marker(j[0])][part[0] :: part[1]]
    print(f"  left out: {len(skipped)} constant-marker combinations (state word markers under none / page / line; check3marker); part {part[0]}/{part[1]}: {len(jobs)} jobs")
    t0 = time.time()
    results = []
    name = f"pilotmarker_p{part[0]}of{part[1]}"
    with Pool(workers) as pool:
        for i, r in enumerate(pool.imap_unordered(marker_pilot_job, jobs, chunksize=2)):
            results.append(r)
            put_progress(name, i + 1, len(jobs), t0)
    put_progress(name, len(jobs), len(jobs), t0, force=True)
    print("MARKER_RESULTS " + compact_marker_results(results, base))
    if part[1] == 1:
        report_marker_pilot(results, len(base), time.time() - t0, workers)


def put_progress(name: str, done: int, total: int, t0: float, force: bool = False) -> None:
    """The job's status in the form lamac_view.PROGRESS reads."""
    import lamac

    elapsed = time.time() - t0
    left = f"{(total - done) * elapsed / done / 60:.0f} min" if done else "?"
    head = f"{name} @{lamac.machine_name()}  machines {done}/{total} marker pilot  {100 * done / max(1, total):.0f}%  left {left}  running {elapsed / 60:.0f} min  {time.strftime('%H:%M:%S')}"
    lamac.put_status(name, head + "\n", Path("lamac_status"), force=force)


MARKER_LINE_LIMIT = 30_000


def compact_marker_results(results: list[dict], base: list[tuple[Machine, int]]) -> str:
    """
    [base index, combo index, floor 1 failed, passed, at, fails joined by spaces, texts] per machine; ValueError
    (fail-loud) when the line would not fit MARKER_LINE_LIMIT.
    """
    index = {str(m): i for i, (m, _) in enumerate(base)}
    rows = [[index[r["base"]], MARKER_COMBOS.index((r["marker"], r["marker_mode"])), int(bool(r["floor1"])), int(r["passed"]), r.get("at") or "", " ".join(r.get("fails") or ()), r["texts"]] for r in results]
    line = json.dumps(rows, separators=(",", ":"))
    if len(line) > MARKER_LINE_LIMIT:
        raise ValueError(f"MARKER_RESULTS of {len(line)} characters would be cut in a try's output (limit {MARKER_LINE_LIMIT}): more parts")
    return line


def expand_marker_results(line: str, base: list[tuple[Machine, int]]) -> list[dict]:
    out = []
    for bi, ci, f1, passed, at, fails, texts in json.loads(line):
        machine = base[bi][0]
        mk, mode = MARKER_COMBOS[ci]
        out.append({"machine": str(dataclasses.replace(machine, marker=mk, marker_mode=mode)), "base": str(machine), "marker": mk, "marker_mode": mode, "floor1": bool(f1), "passed": bool(passed), "at": at or None, "fails": fails.split(), "texts": texts})
    return out


def marker_pilot_merge(paths: list[str]) -> None:
    """The pieces of pilotmarker (try outputs with a MARKER_RESULTS line) put together and reported."""
    results = []
    for path in paths:
        line = next(l for l in Path(path).read_text().splitlines() if l.startswith("MARKER_RESULTS "))
        results.extend(expand_marker_results(line[len("MARKER_RESULTS ") :], marker_pilot_machines()))
    report_marker_pilot(results, SEAM_PILOT, float("nan"), 0)


def report_marker_pilot(results: list[dict], n_base: int, seconds: float, workers: int) -> None:
    survivors_none = {line.rsplit(" | ", 1)[0] for line in sieve_data.load("sieve_seam_survivors") if line.strip()}
    codes = sieve_data.load("sieve_check3_axes")
    print(f"PILOT OF THE MARKER AXIS: the {n_base} machines of pilotseam x {len(MARKER_COMBOS)} marker combinations, constant markers left out = {len(results)} machines;")
    print(f"  floors 2+3 jointly as pilotseam ({', '.join(codes['floor2_kept'] + codes['floor3_kept'])}), {len(LANGUAGES)} languages x F {AXIS_F}.")
    print(f"  Without a marker (pilotseam, scripts/sieve_seam_survivors.json): {len(survivors_none)} of {n_base} pass.")
    print("PREDICTION (written before the numbers): state markers change little (a row sign more per line or word, +-3 points);")
    print("  word_first and word_last pseudorandom break the seam M1 (a free sign at the seam) and pass fewer, line_first")
    print("  pseudorandom about as many as none; no combination passes more than twice the none rate.")
    print(f"\n  {len(results)} machines, {sum(r['texts'] for r in results)} texts in {seconds:.0f} s on {workers} workers")
    rest = [r for r in results if not r["floor1"]]
    print(f"  floor 1 (static, the marker does not touch it) cuts {len(results) - len(rest)} of {len(results)}")
    print("\n  combination            pass floors 1-3   of none-survivors   new (none cut them)   commonest fails")
    for combo in MARKER_COMBOS:
        rs = [r for r in results if (r["marker"], r["marker_mode"]) == combo]
        if not rs:
            continue
        passed = [r for r in rs if r["passed"]]
        kept = sum(r["base"] in survivors_none for r in passed)
        new = len(passed) - kept
        fails = Counter(c for r in rs if not r["floor1"] and not r["passed"] for c in r["fails"])
        print(f"    {combo[0]:10} {combo[1]:12} {len(passed):3} of {len(rs)} = {len(passed) / len(rs):5.1%}   {kept:3} of {len(survivors_none)}   {new:3}   " + ", ".join(f"{c} {n}" for c, n in fails.most_common(4)))
    any_combo = {r["base"] for r in results if r["passed"]}
    print(f"\n  machines passing with SOME marker combination: {len(any_combo)} of {n_base} ({len(any_combo - survivors_none)} not passing without a marker)")
    sieve_data.put("sieve_marker_survivors", [f"{r['machine']} | {r['at']}" for r in results if r["passed"]])
    print(f"  survivors listed in scripts/sieve_marker_survivors.json ({sum(r['passed'] for r in results)})")


def marker_pilot_job(job: tuple) -> dict:
    machine, seed = job
    out = axis_pilot_job(job)
    out["marker"], out["marker_mode"] = machine.marker, machine.marker_mode
    out["base"] = str(dataclasses.replace(machine, marker="none", marker_mode="state"))
    return out


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("what", choices=("check", "pilot", "check3", "pilot3", "check3axes", "pilotaxes", "pilotseam", "check3seam", "check3marker", "pilotmarker", "pilotmarkermerge", "static"))
    p.add_argument("--part", default="0/1", help="pilotmarker: piece k/n of the jobs (every n-th from k)")
    p.add_argument("paths", nargs="*", help="pilotmarkermerge: try outputs of the pieces")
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
    elif a.what == "check3marker":
        global MARKER_AXES
        MARKER_AXES = True
        check3(a.workers, axes=True)
    elif a.what == "pilotmarker":
        k, n = (int(x) for x in a.part.split("/"))
        marker_pilot(a.workers, (k, n))
    elif a.what == "pilotmarkermerge":
        marker_pilot_merge(a.paths)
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
