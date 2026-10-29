"""
The skeleton of the wheel cipher (RemoteFox, 16 Oct 2026): one module that enciphers a plain text and unwinds a
Voynich text for every branch of the skeleton read off the wheel of f57v, the floors 1 to 5 of the stateful breaker
build on it (kostra_fingerprints, kostra_unwind, kostra_alphabet, kostra_inscription, kostra_anneal). Everything
below is a hypothesis of RemoteFox: it sets the order of the runs, never what is ruled out; only a measurement with
a passed control rules out.

Model     one procedure (program + key) for the whole manuscript; only the SETTING of the turning parts changes.
          The recipe is the same for every letter. A and B may have their own settings, each form is measured
          against its own reference.
Parameters (every one a field of Skeleton, so a field of a queue line, never a choice made here)
  ring    the input ring of the key: 2 (the row of seventeen, four times round) or 4 (its items, signs and words)
  cut     where the wheel turns: 23 (sure; rings 3 and 4 turn against 1 and 2) or 34 (the possible second cut;
          ring 4 alone turns)
  family  copy  the piece is copied from ring 3 or 4: whole, first1/2/3, last1/2/3, half1/2, sign, proj_above,
                proj_below (the stretch of the neighbouring ring over the item's arc)
          signs only single signs are written (the row of ring 2, the sign items of ring 4); the words of rings 1
                and 3 are rules only (the seam table below)
  out     the ring the piece is read from (copy: 3 or 4; signs: 2 or 4)
  reach   what the scribe takes where the output ring has a gap under the place (RemoteFox: "nevím, od toho je to
          bruteforce"): at (nothing: the letter is silent), nearest (Wheel.nearest), next (the next item in the
          direction the steps turn, increasing angle). Under at every turning device has 14-90 % silent letters
          and floors 2, 3 and 5 fail their controls
  read    angle (the output item under the angle of the place) or over4 (the ring 3 item over the ring 4 item
          under the place, as the theory reads step 3; differs only for input ring 2, output ring 3)
  turn    when the wheel turns: line (after every line), vword (after every Voynich word written), char (after
          every plain letter); every line starts again from the page's setting (line: page setting + line index
          x step)
  step    k: the wheel moves by the angle to the k-th next glyph of the input ring (not the k-th item: a word item
          of ring 4 holds several glyph places); k = 1 .. N - 1, k = 0 is the stateless comparison
  seam    the rule read off rings 1 and 3 (I90): a group of marks, then a word; pair = (last mark, start of the
          word after), the pairs whose word has no start (row `-`) left out. fwd: a word ending in the mark makes
          the NEXT word start with the start; rev: a word starting with the start makes the word BEFORE it end
          in the mark. A mark (fwd) or start (rev) with two different partners and no majority has no rule
          (open question). none: no seam rule
  seam_mode  overwrite (the first glyph of the next word, rev: the last glyph of the word before, is replaced)
          or prepend (put in front; rev: appended)
  seam_prob  the rule is applied always (1.0) or with this probability per pair (the manuscript holds 58-98 %)
  empty   a letter may write nothing (an item that has no piece at that setting): yes / no. With no, the key
          takes only items that write at every setting
  group   plain letters per Voynich word: 2, 3, 4, 2-4 (drawn per word), 1 (the edge variant). The whole plain
          word is cut by floor 0 (seam_constraints, control passed) and is not a value
  pf, rs  the uncertain readings p/f and r/s on the wheel and the manuscript alike: asis, f / r, p / s, merge.
          With the same fold on both sides f, p and merge give the same numbers (a renaming; no measure here
          names p or f apart, the fingerprints count both as tall), so job generators send asis and merge
  q       the wheel writes no q: strip (a word-initial q of the manuscript taken off) or keep
  form    B (hands 2 and 3) or A (hand 1), each against its own reference
  sh, bench_order  the reading of the benches (TODO.md, RemoteFox 11, 16 and 19 Oct 2026): a bench with a glyph X
          written into it is e + X + e, bare ch is e e. sh bench: sh is such a bench with X one of s, r, d; sh
          glyph: sh one glyph (the reading before 19 Oct 2026). bench_order open: the orders eXe, eeX, Xee are
          alternatives (for cth, ckh, cph, cfh and sh alike); fixed: Xee only (canon_alphabet.DEFAULT_ORDER, as
          before). The default is bench + open; glyph + fixed repeats the older runs (their names carry no suffix).
          The alternatives are solved in the parser: a word of the manuscript and a piece of the wheel carry every
          reading (fingerprints.readings, capped at fingerprints.MOST_READINGS per word, which only cuts words
          with three benches of which two sh), and a word parses when one of its readings splits into pieces
          (variants). Measures that need one text (shapes, fingerprints) see the canonical reading (X at the
          front, sh as s e e), the same on the manuscript and on the device's cipher (Device.tables)
Geometry  wheel_programs.Wheel (f57v_prstence.tsv). A setting is the index j of a glyph place of the input ring
          (ring 2: 68 places, ring 4: 59); the turning rings stand turned by the angle from place 0 to place j.
          The input item sits at its own middle angle; the output item is the item of the output ring at that
          angle (radial reading through the cut), none in a gap. Pieces are cut into glyphs in the alphabet of
          the fingerprints (fingerprints.piece_glyphs: ch -> e e, t and f kept) and folded by pf and rs.
Encipher  plain letters in groups, laid into the lines of the manuscript pages (the word counts of every line);
          a word whose letters all write nothing is not written (and in turn vword the wheel does not turn).
Unwind    the inverse, without a key: every word of a line, at the setting the schedule gives it, split into 1 to
          4 letter pieces of the device (silent letters where empty is yes), the seam undone first (a stripped
          start or end, or a glyph that may be anything where the rule overwrote it). The page's setting is the
          one that parses the most words of the page. Output: per word the item sets of its letters.
Control   check(skeleton): a plain text enciphered by the skeleton itself (random key and page settings) must
          unwind at its true settings with every word parsed and the true items among the candidates; run for
          every branch by tests/test_kostra.py.

Run from data/ (the table of devices, the control of every 25th branch; tests/test_kostra.py runs a few):
PYTHONPATH=../scripts uv run --project .. python ../scripts/kostra.py --every 25 > kostra_run.txt
"""

from __future__ import annotations

import sys
import math
import random
import argparse
import itertools
from pathlib import Path
from functools import lru_cache
from collections import Counter
from dataclasses import field
from dataclasses import dataclass

sys.path.insert(0, str(Path(__file__).resolve().parent))
import corpus  # noqa: E402
import metrics  # noqa: E402
import lamac_kolo as kolo  # noqa: E402
import lamac_sito as sito  # noqa: E402
import wheel_programs as wp  # noqa: E402
import fingerprints as fp  # noqa: E402
import f57v_mark_readings as marks  # noqa: E402
from word_parts import parts  # noqa: E402
from language_model import Language  # noqa: E402

FORMS = {"B": "23", "A": "1"}
RINGS = (2, 4)
CUTS = {"23": frozenset({3, 4}), "34": frozenset({4})}
TURNS = ("vword", "char", "line")
COPY_EMITS = ("whole", "first1", "first2", "first3", "last1", "last2", "last3", "half1", "half2", "sign", "proj_above", "proj_below")
FAMILIES = {"copy": (3, 4), "signs": (2, 4)}
SEAMS = ("none", "fwd", "rev")
REACHES = ("at", "nearest", "next")
READS = ("angle", "over4")
SEAM_MODES = ("overwrite", "prepend")
SEAM_PROBS = (1.0, 0.8, 0.6)
WORD_LETTERS = 12
GROUPS = {"2-4": (2, 4), "2": (2, 2), "3": (3, 3), "4": (4, 4), "1": (1, 1), "1-8": (1, 8), "word": (1, WORD_LETTERS)}
PF = {"asis": {}, "f": {"p": "f"}, "p": {"f": "p"}, "merge": {"f": "p"}}
RS = {"asis": {}, "r": {"s": "r"}, "s": {"r": "s"}, "merge": {"s": "r"}}
SENT_PF = ("asis", "merge")
SENT_RS = ("asis", "merge")
STACK = "careful"
ALIGN_ROUNDS = 4
ALIGNS = ("histogram", "coverage", "description")
DESCRIPTION_ROUNDS = 8
COMMON_RANK_ITERS = 10
COMMON_REFIT = 3
QUICK_ITERS = 3
EM_ITERS = 30
EM_PRIOR = 0.01
PLAIN_LANG = "ofr"
OLD_READING = ("glyph", "fixed")
ALPHABET = "units"  # the canon of 20 Oct 2026: the a family one unit, a bare c a begun bench, t and k apart (fingerprints.readings)

Word = tuple[str, ...]
Line = list[Word]


@dataclass(frozen=True)
class Skeleton:
    ring: int = 2
    cut: str = "23"
    family: str = "copy"
    out: int = 4
    emit: str = "whole"
    turn: str = "vword"
    step: int = 1
    seam: str = "none"
    seam_mode: str = "overwrite"
    seam_prob: float = 1.0
    empty: bool = False
    group: str = "2-4"
    pf: str = "asis"
    rs: str = "asis"
    q: str = "keep"
    form: str = "B"
    reach: str = "at"
    read: str = "angle"
    sh: str = "bench"
    bench_order: str = "open"

    def __post_init__(self) -> None:
        if self.ring not in RINGS or self.cut not in CUTS or self.out not in FAMILIES.get(self.family, ()):
            raise ValueError(f"no such device: ring {self.ring}, cut {self.cut}, {self.family} from ring {self.out}")
        if self.family == "signs" and self.emit != "sign":
            raise ValueError("the family signs writes signs only (emit sign)")
        if self.emit not in COPY_EMITS or self.turn not in TURNS or self.seam not in SEAMS or self.seam_mode not in SEAM_MODES:
            raise ValueError(f"unknown value in {self}")
        if self.group not in GROUPS or self.pf not in PF or self.rs not in RS or self.q not in ("strip", "keep") or self.form not in FORMS:
            raise ValueError(f"unknown value in {self}")
        if self.reach not in REACHES or self.read not in READS:
            raise ValueError(f"unknown value in {self}")
        if self.sh not in fp.SH_READINGS or self.bench_order not in fp.BENCH_ORDERS:
            raise ValueError(f"unknown value in {self}")

    @property
    def device_name(self) -> str:
        return f"k{self.ring}c{self.cut}{self.family}{self.out}{self.emit}" + ("" if self.reach == "at" else f"r{self.reach}") + ("" if self.read == "angle" else "o4")

    @property
    def seam_name(self) -> str:
        if self.seam == "none":
            return "seamnone"
        return f"seam{self.seam}{self.seam_mode[:2]}{round(self.seam_prob * 100)}"

    @property
    def name(self) -> str:
        return f"{self.device_name}_{self.turn}{self.step}_{self.seam_name}_e{int(self.empty)}_g{self.group}_pf{self.pf}_rs{self.rs}_q{self.q}_{self.form}{self.reading_name}"

    @property
    def reading_name(self) -> str:
        """Empty for the reading before 19 Oct 2026 (sh glyph, fixed order), so that old names keep their meaning."""
        return "" if (self.sh, self.bench_order) == OLD_READING else f"_sh{self.sh}_{self.bench_order}"

    def args(self) -> list[str]:
        """The skeleton as arguments of a queue line (add_arguments / from_args read them back)."""
        out = [
            "--ring",
            str(self.ring),
            "--cut",
            self.cut,
            "--family",
            self.family,
            "--out",
            str(self.out),
            "--emit",
            self.emit,
            "--turn",
            self.turn,
            "--seam",
            self.seam,
            "--seam-mode",
            self.seam_mode,
            "--seam-prob",
            f"{self.seam_prob:g}",
            "--group",
            self.group,
            "--pf",
            self.pf,
            "--rs",
            self.rs,
            "--q",
            self.q,
            "--form",
            self.form,
            "--reach",
            self.reach,
            "--read",
            self.read,
            "--sh",
            self.sh,
            "--bench-order",
            self.bench_order,
        ]
        return out + (["--empty"] if self.empty else [])


def add_arguments(p: argparse.ArgumentParser) -> None:
    """The fields of Skeleton (all but step) as options of a floor script."""
    p.add_argument("--ring", type=int, choices=RINGS, default=2)
    p.add_argument("--cut", choices=tuple(CUTS), default="23")
    p.add_argument("--family", choices=tuple(FAMILIES), default="copy")
    p.add_argument("--out", type=int, choices=(2, 3, 4), default=4)
    p.add_argument("--emit", choices=COPY_EMITS, default="whole")
    p.add_argument("--turn", choices=TURNS, default="vword")
    p.add_argument("--seam", choices=SEAMS, default="none")
    p.add_argument("--seam-mode", choices=SEAM_MODES, default="overwrite")
    p.add_argument("--seam-prob", type=float, default=1.0)
    p.add_argument("--empty", action="store_true")
    p.add_argument("--group", choices=tuple(GROUPS), default="2-4", help="plain letters per written word: a range, or word = the plain words themselves (1 to WORD_LETTERS letters)")
    p.add_argument("--pf", choices=tuple(PF), default="asis")
    p.add_argument("--rs", choices=tuple(RS), default="asis")
    p.add_argument("--q", choices=("strip", "keep"), default="keep", help="q at the start of a word: keep (default; stripping it was never RemoteFox's reading) or strip")
    p.add_argument("--form", choices=tuple(FORMS), default="B")
    p.add_argument("--reach", choices=REACHES, default="at")
    p.add_argument("--read", choices=READS, default="angle")
    p.add_argument("--sh", choices=fp.SH_READINGS, default="bench", help="sh as a bench with s, r or d (default) or as one glyph (before 19 Oct 2026)")
    p.add_argument("--bench-order", choices=fp.BENCH_ORDERS, default="open", help="eXe, eeX, Xee as alternatives (default) or Xee only (before 19 Oct 2026)")


def from_args(args: argparse.Namespace, step: int = 0) -> Skeleton:
    return Skeleton(
        args.ring,
        args.cut,
        args.family,
        args.out,
        args.emit,
        args.turn,
        step,
        args.seam,
        args.seam_mode,
        args.seam_prob,
        args.empty,
        args.group,
        args.pf,
        args.rs,
        args.q,
        args.form,
        args.reach,
        args.read,
        args.sh,
        args.bench_order,
    )


def devices() -> list[tuple[int, str, str, int, str]]:
    """Every (ring, cut, family, out, emit) of the skeleton, the row of seventeen first."""
    out = []
    for ring in RINGS:
        for cut in CUTS:
            for family, rings in FAMILIES.items():
                for o in rings:
                    for emit in COPY_EMITS if family == "copy" else ("sign",):
                        out.append((ring, cut, family, o, emit))
    return out


def device_variants() -> list[tuple[int, str, str, int, str, str, str]]:
    """Every device with every reach and read: read over4 only where it differs (input ring 2, output ring 3)."""
    out = []
    for reach in REACHES:
        for read in READS:
            for ring, cut, family, o, emit in devices():
                if read == "over4" and not (ring == 2 and o == 3):
                    continue
                out.append((ring, cut, family, o, emit, reach, read))
    return out


def fold_of(pf: str, rs: str) -> dict[str, str]:
    return PF[pf] | RS[rs]


def folded(word: Word, fold: dict[str, str]) -> Word:
    return tuple(fold.get(g, g) for g in word) if fold else word


@lru_cache(maxsize=1)
def wheel() -> wp.Wheel:
    return wp.Wheel(kolo.load_rings())


class Device:
    """
    The pieces a device writes: for every setting and every item of the input ring, a word or None (tables: the
    canonical reading, what encipher writes) and every reading of it (readings: what the parser matches).
    """

    def __init__(self, sk: Skeleton, base: wp.Wheel | None = None):
        self.sk = sk
        self.wheel = base or wheel()
        self.fold = fold_of(sk.pf, sk.rs)
        self.places = glyph_places(self.wheel, sk.ring)
        self.n_settings = len(self.places)
        self.n_items = len(self.wheel.rings[sk.ring])
        self.turning = CUTS[sk.cut]
        self.readings = [self.table(s) for s in range(self.n_settings)]
        self.tables = [[r[0] if r else None for r in t] for t in self.readings]
        self.stateful = any(t != self.readings[0] for t in self.readings)
        self.always = [i for i in range(self.n_items) if all(t[i] is not None for t in self.tables)]
        self.writing = [i for i in range(self.n_items) if any(t[i] is not None for t in self.tables)]
        self.longest = max((len(p) for t in self.readings for r in t if r for p in r), default=1)
        self.by_piece = [index_readings(t) for t in self.readings]
        self.silent = [tuple(i for i, p in enumerate(t) if p is None) for t in self.tables]

    def rotation(self, ring: int, setting: int) -> float:
        if ring not in self.turning:
            return 0.0
        return (self.places[setting] - self.places[0]) % 360

    def table(self, setting: int) -> list[tuple[Word, ...] | None]:
        return [self.piece(item, setting) for item in range(len(self.wheel.rings[self.sk.ring]))]

    def piece(self, item: int, setting: int) -> tuple[Word, ...] | None:
        """Every reading of the piece the item writes at the setting, the canonical first; None: it writes nothing."""
        sk, w = self.sk, self.wheel
        angle = (w.mid[sk.ring][item] + self.rotation(sk.ring, setting)) % 360
        if sk.read == "over4" and sk.ring == 2 and sk.out == 3:
            j4 = self.locate(4, (angle - self.rotation(4, setting)) % 360)
            if j4 is None:
                return None
            angle = (w.mid[4][j4] + self.rotation(4, setting)) % 360
        j = self.locate(sk.out, (angle - self.rotation(sk.out, setting)) % 360)
        if j is None:
            return None
        text = emitted(w, sk.out, j, sk.emit, lambda r: self.rotation(r, setting))
        if not text:
            return None
        return tuple(dict.fromkeys(folded(r, self.fold) for r in fp.piece_readings(text, sk.sh, sk.bench_order, ALPHABET)))

    def locate(self, ring: int, angle: float) -> int | None:
        """The item of the ring at the angle (in the ring's own frame); in a gap as reach says: nothing, the nearest
        item, or the next item in the direction the steps turn (increasing angle)."""
        w = self.wheel
        j = w.at_angle(ring, angle)
        if j is not None or self.sk.reach == "at":
            return j
        if self.sk.reach == "nearest":
            return w.nearest(ring, angle)
        return min(range(len(w.rings[ring])), key=lambda i: (w.rings[ring][i][1] - angle) % 360)


def glyph_places(w: wp.Wheel, ring: int) -> list[float]:
    """The angle of every glyph of the ring, item by item (the glyphs of an item share its arc evenly)."""
    out = []
    for (_, s, e), glyphs in zip(w.rings[ring], w.glyphs[ring]):
        span = (e - s) % 360
        out.extend((s + span * (k + 0.5) / len(glyphs)) % 360 for k in range(len(glyphs)))
    return out


def emitted(w: wp.Wheel, ring: int, j: int, emit: str, rotation) -> str | None:
    """The text an emit takes from item j of the ring (wheel_programs' emits, first1 / last1 added, angles turned)."""
    g = w.glyphs[ring][j]
    if emit in ("proj_above", "proj_below"):
        return projection(w, ring, j, ring - 1 if emit == "proj_above" else ring + 1, rotation)
    if emit in ("first1", "last1"):
        if len(g) <= 1:
            return None
        return g[0] if emit == "first1" else g[-1]
    return w.emit((ring, j), emit, 0)


def projection(w: wp.Wheel, ring: int, j: int, target: int, rotation) -> str | None:
    if target not in w.rings:
        return None
    _, s, e = w.rings[ring][j]
    shift = rotation(ring) - rotation(target)
    s, e = (s + shift) % 360, (e + shift) % 360
    found = []
    for (_, s2, e2), glyphs in zip(w.rings[target], w.glyphs[target]):
        span = (e2 - s2) % 360
        for k, glyph in enumerate(glyphs):
            a = (s2 + span * (k + 0.5) / len(glyphs)) % 360
            if (a - s) % 360 <= (e - s) % 360:
                found.append((a, glyph))
    return "".join(glyph for _, glyph in sorted(found, key=lambda x: (x[0] - s) % 360)) or None


def index_pieces(table: list[Word | None]) -> dict:
    """Piece -> items, and the same with the first or the last glyph left open: (piece, None, 0) / (piece, None, -1)."""
    return index_readings([None if piece is None else (piece,) for piece in table])


def index_readings(table: list[tuple[Word, ...] | None]) -> dict:
    """index_pieces over every reading of every item's piece (an item stands once under a key)."""
    out: dict = {}
    for item, pieces in enumerate(table):
        for piece in pieces or ():
            for key in (piece, ("first", piece[1:]), ("last", piece[:-1])):
                found = out.setdefault(key, [])
                if not found or found[-1] != item:
                    found.append(item)
    return {k: tuple(v) for k, v in out.items()}


@dataclass(frozen=True)
class SeamTables:
    fwd: dict[str, str]
    rev: dict[str, str]
    pairs: tuple[tuple[str, str], ...]
    undecided_fwd: tuple[str, ...]
    undecided_rev: tuple[str, ...]


@lru_cache(maxsize=16)
def seam_tables(pf: str = "asis", rs: str = "asis") -> SeamTables:
    """The pairs (last mark of a group, start of the word after it) of rings 1 and 3, folded; majority per side."""
    fold = fold_of(pf, rs)
    pairs = []
    for ring, written in (("1", marks.RING1), ("3", marks.RING3)):
        for example in marks.groups(ring, written):
            last = example.marks[-1]
            mark = fp.piece_readings(f"@{last};" if last.isdigit() else last, alphabet=ALPHABET)[0][-1]
            after = fp.piece_readings(example.after, alphabet=ALPHABET)[0]
            start = parts(after)[0]
            if start == "-":
                continue
            if len(start) != 1:
                raise ValueError(f"start {start!r} of {example.after!r} is not one glyph")
            pairs.append((fold.get(mark, mark), fold.get(start, start)))
    fwd, undecided_fwd = majority(pairs)
    rev, undecided_rev = majority([(b, a) for a, b in pairs])
    return SeamTables(fwd, rev, tuple(pairs), undecided_fwd, undecided_rev)


def majority(pairs: list[tuple[str, str]]) -> tuple[dict[str, str], tuple[str, ...]]:
    by: dict[str, dict[str, int]] = {}
    for a, b in pairs:
        by.setdefault(a, {}).setdefault(b, 0)
        by[a][b] += 1
    out, undecided = {}, []
    for a, counts in by.items():
        best = sorted(counts.values(), reverse=True)
        if len(best) > 1 and best[0] == best[1]:
            undecided.append(a)
            continue
        out[a] = max(counts, key=counts.get)
    return out, tuple(sorted(undecided))


def apply_seam(line: Line, sk: Skeleton, tables: SeamTables, rng: random.Random) -> Line:
    """
    The seam rule over a written line: fwd pair by pair from the left, rev from the right, so that the condition
    of every pair (the end before, the start after) is read on the final text, as the unwinding reads it.
    """
    if sk.seam == "none":
        return line

    out = list(line)
    order = range(len(out) - 1) if sk.seam == "fwd" else range(len(out) - 2, -1, -1)
    for k in order:
        a, b = out[k], out[k + 1]
        if sk.seam == "fwd":
            start = tables.fwd.get(a[-1])
            if start is None or (sk.seam_prob < 1 and rng.random() >= sk.seam_prob):
                continue
            out[k + 1] = (start, *(b[1:] if sk.seam_mode == "overwrite" else b))
            continue

        mark = tables.rev.get(b[0])
        if mark is None or (sk.seam_prob < 1 and rng.random() >= sk.seam_prob):
            continue
        out[k] = (*(a[:-1] if sk.seam_mode == "overwrite" else a), mark)
    return out


@dataclass
class Page:
    name: str
    paragraphs: list[list[Line]]
    hand: str = ""

    @property
    def lines(self) -> list[Line]:
        return [line for paragraph in self.paragraphs for line in paragraph]


@lru_cache(maxsize=8)
def raw_pages(form: str, sh: str = "bench", bench_order: str = "open") -> tuple[Page, ...]:
    """
    The pages of a form, paragraphs of lines of words in the alphabet of the fingerprints, nothing folded; a word
    with several readings (sh, bench_order: see the module) is a fingerprints.Reading.
    """
    layers = metrics.LAYERS[STACK]
    pages: dict[str, Page] = {}
    for paragraph in corpus.paragraph_tokens(language=form, hands=FORMS[form]):
        lines = [[fp.read_word(w, sh, bench_order, ALPHABET) for token in line for w in corpus.words_of(token, layers)] for line in paragraph]
        lines = [line for line in lines if line]
        if not lines:
            continue
        name = paragraph[0][0].page
        pages.setdefault(name, Page(name, [], paragraph[0][0].hand)).paragraphs.append(lines)
    return tuple(pages.values())


def manuscript(form: str, q: str, pf: str, rs: str, sh: str = "bench", bench_order: str = "open") -> list[Page]:
    """The pages of the form with q and the folds applied, read as sh and bench_order say (see the module)."""
    fold = fold_of(pf, rs)
    out = []
    for page in raw_pages(form, sh, bench_order):
        paragraphs = []
        for paragraph in page.paragraphs:
            lines = [[w for w in (manuscript_word(word, q, fold) for word in line) if w] for line in paragraph]
            lines = [line for line in lines if line]
            if lines:
                paragraphs.append(lines)
        if paragraphs:
            out.append(Page(page.name, paragraphs, page.hand))
    return out


def manuscript_word(word: Word, q: str, fold: dict[str, str]) -> Word:
    """q and the fold on every reading of the word; empty when nothing is left."""
    alts = [a[1:] if q == "strip" and a[:1] == ("q",) else a for a in fp.alternatives(word)]
    alts = [folded(a, fold) for a in alts if a]
    return fp.as_word(tuple(alts)) if alts else ()


def shape(pages: list[Page]) -> list[list[list[int]]]:
    """Word counts per line, per paragraph, per page."""
    return [[[len(line) for line in paragraph] for paragraph in page.paragraphs] for page in pages]


def plain_letters(lang: Language, n_letters: int, rng: random.Random) -> str:
    """Running plain text of the language's held-out words, spaces dropped, from a random place."""
    stream = "".join(lang.held_out)
    if len(stream) <= n_letters:
        return stream
    start = rng.randrange(len(stream) - n_letters)
    return stream[start : start + n_letters]


def plain_text(lang: Language, n_letters: int, rng: random.Random) -> str:
    """Running plain text with its spaces (whole words, at most WORD_LETTERS letters each), about n_letters letters, from a random place."""
    words = lang.held_out
    start = rng.randrange(max(1, len(words)))
    out, total = [], 0
    for i in range(len(words)):
        w = words[(start + i) % len(words)][:WORD_LETTERS]
        out.append(w)
        total += len(w)
        if total >= n_letters:
            break
    return " ".join(out)


def chunks_of(letters: str, sk: Skeleton, rng: random.Random):
    """The plain letters of one written word after another: the plain words (group word, letters with spaces) or lo..hi letters at random."""
    if sk.group == "word":
        yield from (w for w in letters.split() if w)
        return
    lo, hi = GROUPS[sk.group]
    at = 0
    while True:
        g = rng.randint(lo, hi)
        if at + g > len(letters):
            return
        yield letters[at : at + g]
        at += g


def random_key(device: Device, letters: str, rng: random.Random) -> dict[str, int]:
    """Letter -> item, injective, over the items that write at every setting (empty no) or at some setting."""
    alphabet = sorted(set(letters))
    items = list(device.writing if device.sk.empty else device.always)
    if len(items) < len(alphabet):
        raise ValueError(f"{device.sk.device_name} empty {device.sk.empty}: {len(items)} items for {len(alphabet)} letters")
    rng.shuffle(items)
    return dict(zip(alphabet, items))


def line_start(sk: Skeleton, page_setting: int, line_index: int, n: int) -> int:
    return (page_setting + (sk.step * line_index if sk.turn == "line" else 0)) % n


def encipher(
    device: Device, sk: Skeleton, key: dict[str, int], letters: str, layout: list[list[list[int]]], page_settings: list[int], rng: random.Random
) -> tuple[list[Page], list[list[list[tuple]]]]:
    """
    The plain letters laid into the layout (pages of paragraphs of line word counts) under the skeleton; the seam
    rule applied per line; a letter the key does not hold (rare, outside the window the key was made on) is
    skipped and turns nothing. Returns the pages and, per page and line, the truth of every written word (setting at
    its first letter, the items of its letters) for the controls.
    """
    n = device.n_settings
    tables = seam_tables(sk.pf, sk.rs)
    chunks = chunks_of(letters, sk, rng)
    pages, truth = [], []
    for p, paragraphs in enumerate(layout):
        page_out, page_truth, line_index = [], [], 0
        for paragraph in paragraphs:
            para_out = []
            for size in paragraph:
                setting = line_start(sk, page_settings[p], line_index, n)
                words, info = [], []
                for _ in range(size):
                    chunk = next(chunks, None)
                    if chunk is None:
                        break
                    first, glyphs, items = setting, [], []
                    for letter in chunk:
                        item = key.get(letter)
                        if item is None:
                            continue

                        piece = device.tables[setting][item]
                        if piece is None and not sk.empty:
                            raise ValueError(f"item {item} writes nothing at setting {setting} and empty is no")
                        glyphs.extend(piece or ())
                        items.append(item)
                        if sk.turn == "char":
                            setting = (setting + sk.step) % n
                    if not glyphs:
                        continue
                    words.append(tuple(glyphs))
                    info.append((first, tuple(items)))
                    if sk.turn == "vword":
                        setting = (setting + sk.step) % n
                if words:
                    para_out.append(apply_seam(words, sk, tables, rng))
                    page_truth.append(info)
                    line_index += 1
            if para_out:
                page_out.append(para_out)
        pages.append(Page(f"cipher{p}", page_out))
        truth.append(page_truth)
    return pages, truth


@dataclass(frozen=True)
class Variant:
    """A word as the device wrote it before the seam: its glyphs and which end may be anything."""

    core: Word
    open_first: bool = False
    open_last: bool = False


def variants(line: Line, k: int, sk: Skeleton, tables: SeamTables) -> tuple[Variant, ...]:
    """
    The words the device may have written at place k of a line, the seam undone (empty: the word cannot be): every
    reading of the word (fingerprints.alternatives) under every last glyph of a reading of the word before and
    every first glyph of a reading of the word after. The neighbours' readings are not tied to the reading their
    own parse takes (an upper bound; it matters only for a seam rule at a bench on a word's edge).
    """
    before = {a[-1] for a in fp.alternatives(line[k - 1])} if k > 0 else {None}
    after = {a[0] for a in fp.alternatives(line[k + 1])} if k + 1 < len(line) else {None}
    out: dict[Variant, None] = {}
    for word in fp.alternatives(line[k]):
        for last in before:
            for first in after:
                out.update(dict.fromkeys(unseamed(tuple(word), last, first, sk, tables)))
    return tuple(out)


def unseamed(word: Word, last: str | None, first: str | None, sk: Skeleton, tables: SeamTables) -> tuple[Variant, ...]:
    """The variants of one reading of a word between the last glyph of the word before and the first of the word after (None: no word)."""
    if sk.seam == "fwd" and last is not None and (start := tables.fwd.get(last)) is not None:
        if word[0] != start:
            return (Variant(word),) if sk.seam_prob < 1 else ()
        if sk.seam_mode == "overwrite":
            return (Variant(word, open_first=True),)
        return (Variant(word[1:]), Variant(word)) if sk.seam_prob < 1 else (Variant(word[1:]),)
    if sk.seam == "rev" and first is not None and (mark := tables.rev.get(first)) is not None:
        if word[-1] != mark:
            return (Variant(word),) if sk.seam_prob < 1 else ()
        if sk.seam_mode == "overwrite":
            return (Variant(word, open_last=True),)
        return (Variant(word[:-1]), Variant(word)) if sk.seam_prob < 1 else (Variant(word[:-1]),)
    return (Variant(word),)


Parse = tuple[tuple[int, ...] | None, ...]


def parse_word(device: Device, variant: Variant, entry: int, step_in_word: int, lo: int, hi: int) -> dict[int, Parse]:
    """
    Every number of letters c (lo..hi) under which the device writes the word from setting `entry`, letter j at
    entry + j * step_in_word: c -> the first parse found (per letter the items that write its piece, None for a
    silent letter). Pieces before silent letters, long pieces before short ones.
    """
    core, n = variant.core, len(variant.core)
    n_set = device.n_settings
    empty = device.sk.empty
    found: dict[int, Parse] = {}
    dead: set[tuple[int, int]] = set()
    acc: list = []

    def go(p: int, j: int) -> bool:
        if (p, j) in dead:
            return False
        before = len(found)
        if p == n and j >= lo and j not in found:
            found[j] = tuple(acc)
        if j < hi:
            s = (entry + j * step_in_word) % n_set
            index = device.by_piece[s]
            for length in range(min(device.longest, n - p), 0, -1):
                items = index.get(piece_key(core, p, length, variant))
                if items:
                    acc.append(items)
                    go(p + length, j + 1)
                    acc.pop()
            if empty and device.silent[s]:
                acc.append(None)
                go(p, j + 1)
                acc.pop()
        if len(found) == before:
            dead.add((p, j))
            return False
        return True

    go(0, 0)
    return found


def piece_key(core: Word, p: int, length: int, variant: Variant):
    segment = core[p : p + length]
    if variant.open_first and p == 0:
        return ("first", segment[1:])
    if variant.open_last and p + length == len(core):
        return ("last", segment[:-1])
    return segment


@dataclass
class Unwound:
    """The unwinding of a text: per page its setting, per line per word the parse (None: not parsed)."""

    settings: list[int]
    lines: list[list[Parse | None]]
    words: int
    parsed: int

    @property
    def coverage(self) -> float:
        return self.parsed / max(1, self.words)


@dataclass
class Unwinder:
    """Unwinds pages under one skeleton; the parses of (word, setting) are cached when they do not hang on the step."""

    device: Device
    sk: Skeleton
    cache: dict = field(default_factory=dict)
    align: str = "histogram"

    def __post_init__(self) -> None:
        if self.align not in ALIGNS:
            raise ValueError(f"unknown alignment {self.align}")
        self.tables = seam_tables(self.sk.pf, self.sk.rs)
        self.lo, self.hi = GROUPS[self.sk.group]

    def at(self, sk: Skeleton) -> Unwinder:
        """The same device and branch at another step (the cache kept where it does not depend on the step)."""
        out = Unwinder(self.device, sk, self.cache if sk.turn != "char" else {}, self.align)
        return out

    def parses(self, variant_set: tuple[Variant, ...], entry: int) -> dict[int, Parse]:
        step_in_word = self.sk.step if self.sk.turn == "char" else 0
        key = (variant_set, entry, step_in_word)
        hit = self.cache.get(key)
        if hit is None:
            hit = {}
            for v in variant_set:
                for c, parse in parse_word(self.device, v, entry, step_in_word, self.lo, self.hi).items():
                    hit.setdefault(c, parse)
            self.cache[key] = hit
        return hit

    def unwind(self, pages: list[Page], given: list[int] | None = None) -> Unwound:
        """Every page at its best setting (or at `given`), every line from the page's setting."""
        settings, lines, words, parsed = [], [], 0, 0
        for p, page in enumerate(pages):
            candidates = [given[p]] if given is not None else range(self.device.n_settings)
            best = None
            for s in candidates:
                result = [self.unwind_line(line, line_start(self.sk, s, i, self.device.n_settings)) for i, line in enumerate(page.lines)]
                score = sum(1 for line in result for x in line if x is not None)
                if best is None or score > best[0]:
                    best = (score, s, result)
            score, s, result = best
            settings.append(s)
            lines.extend(result)
            words += sum(len(line) for line in page.lines)
            parsed += score
        return Unwound(settings, lines, words, parsed)

    def unwind_aligned(self, pages: list[Page], rounds: int = ALIGN_ROUNDS) -> Unwound:
        """
        The page settings without a key: at a wrong setting the unwound items of a page are (nearly) the true ones
        shifted round the ring, so every page takes the setting whose item histogram is the likeliest under the
        pooled histogram of the other pages (rounds of it, from setting 0), as a Vigenere text is aligned. The
        settings come out right up to one offset common to all pages, which only renames the items. With align
        "coverage" the settings are chosen by align_by_coverage instead (the histogram alignment loses the true
        settings of a plant: the even split of the candidates flattens the histograms), with "description" by
        align_pages (never longer than one common setting; floor 2 measure v4, floor 3 after it).
        """
        n = self.device.n_settings
        per_setting = [[self.unwind([page], [s]) for s in range(n)] for page in pages]
        if self.align == "coverage":
            self.aligned = (align_by_coverage(per_setting, self.device.n_items, rounds), per_setting)
            return self.aligned_at(0)
        if self.align == "description":
            self.alignment = align_pages(per_setting, self.device.n_items, uncut_word_bits(self.sk.group, self.device.n_items))
            self.aligned = (self.alignment.settings, per_setting)
            return self.aligned_at(0)
        histograms = [[item_histogram(u.lines) for u in row] for row in per_setting]
        chosen = [0] * len(pages)
        for _ in range(rounds):
            for p in range(len(pages)):
                pool: Counter = Counter()
                for q, s in enumerate(chosen):
                    if q != p:
                        pool.update(histograms[q][s])
                total = sum(pool.values()) + 0.5 * self.device.n_items
                chosen[p] = max(range(n), key=lambda s: likelihood(histograms[p][s], pool, total))
        self.aligned = (chosen, per_setting)
        return self.aligned_at(0)

    def aligned_at(self, offset: int, pages: list[int] | None = None) -> Unwound:
        """The aligned pages (all, or the given indices) with every setting moved by one common offset (after unwind_aligned)."""
        chosen, per_setting = self.aligned
        n = self.device.n_settings
        indices = range(len(chosen)) if pages is None else pages
        picked = [per_setting[p][(chosen[p] + offset) % n] for p in indices]
        return Unwound([(chosen[p] + offset) % n for p in indices], [line for u in picked for line in u.lines], sum(u.words for u in picked), sum(u.parsed for u in picked))

    def unwind_line(self, line: Line, start: int) -> list[Parse | None]:
        """
        The most words of the line parsed: a dynamic programme over the setting before every word; a word not
        parsed lets the setting go on as any number of letters of the group would (turn char), or as one word.
        """
        sk = self.sk
        states = self.with_unwritten({start: (0, [])})
        for k in range(len(line)):
            options = variants(line, k, sk, self.tables)
            nxt: dict[int, tuple[int, list]] = {}
            for s, (score, path) in states.items():
                found = self.parses(options, s) if options else {}
                for c, parse in found.items():
                    after = self.after(s, c)
                    if after not in nxt or nxt[after][0] < score + 1:
                        nxt[after] = (score + 1, [*path, parse])
                for c in range(self.lo, self.hi + 1) if sk.turn == "char" else (1,):
                    after = self.after(s, c)
                    if after not in nxt or nxt[after][0] < score:
                        nxt[after] = (score, [*path, None])
            states = self.with_unwritten(nxt)
        return max(states.values(), key=lambda x: x[0])[1] if states else []

    def with_unwritten(self, states: dict[int, tuple[int, list]]) -> dict[int, tuple[int, list]]:
        """
        Turn char with empty letters: a group whose letters all write nothing is not written, but its letters turn
        the wheel; any number of such unwritten words may stand before any word.
        """
        if self.sk.turn != "char" or not self.sk.empty:
            return states

        out = dict(states)
        frontier = list(states)
        while frontier:
            s = frontier.pop()
            score, path = out[s]
            for c in range(self.lo, self.hi + 1):
                after = self.after(s, c)
                if after not in out or out[after][0] < score:
                    out[after] = (score, path)
                    frontier.append(after)
        return out

    def after(self, s: int, letters: int) -> int:
        if self.sk.turn == "char":
            return (s + letters * self.sk.step) % self.device.n_settings
        if self.sk.turn == "vword":
            return (s + self.sk.step) % self.device.n_settings
        return s


def item_histogram(lines: list[list[Parse | None]]) -> Counter:
    """Items of the written letters of the parsed words, a letter with several candidate items split evenly."""
    out: Counter = Counter()
    for line in lines:
        for parse in line:
            for cands in parse or ():
                for item in cands or ():
                    out[item] += 1 / len(cands)
    return out


def letter_sets(lines: list[list[Parse | None]]) -> Counter:
    """The candidate item sets of the written letters of the parsed words, counted."""
    return Counter(cands for line in lines for parse in line for cands in parse or () if cands)


def item_em(sets: Counter, n_items: int, iters: int = EM_ITERS, start: dict | None = None) -> dict[int, float]:
    """
    The item distribution that makes the letters likeliest when every letter is one of its candidate items (EM; a
    little added to every item). Unlike the even split of item_histogram it resolves a candidate set to the item
    that the other letters favour: on the true wheel a plain letter is one item at every setting, while the items
    it shares a piece with change with the setting.
    """
    n = sum(sets.values())
    p = dict(start) if start else dict.fromkeys(range(n_items), 1 / n_items)
    if not n:
        return p
    for _ in range(iters):
        new = Counter()
        for cands, m in sets.items():
            z = sum(p[i] for i in cands)
            for i in cands:
                new[i] += m * p[i] / z
        p = {i: (new[i] + EM_PRIOR) / (n + EM_PRIOR * n_items) for i in range(n_items)}
    return p


def set_loglik(sets: Counter, p: dict[int, float]) -> float:
    """Log2 likelihood of the letters under p (a letter: the sum over its candidates)."""
    return sum(m * math.log2(sum(p[i] for i in cands)) for cands, m in sets.items())


def align_by_coverage(per_setting: list[list[Unwound]], n_items: int, rounds: int = ALIGN_ROUNDS) -> list[int]:
    """
    Every page at a setting that parses the most of its words (a plant parses wholly at its true setting only on
    most devices); among those ties, rounds of hard EM: the setting whose letters are likeliest under the item
    distribution of the pooled pages (item_em).
    """
    sets = [[letter_sets(u.lines) for u in row] for row in per_setting]
    tops = []
    for row in per_setting:
        best = max(u.parsed for u in row)
        tops.append([s for s, u in enumerate(row) if u.parsed == best])
    chosen = [t[0] for t in tops]
    p = None
    for _ in range(rounds):
        pool: Counter = Counter()
        for q, s in enumerate(chosen):
            pool.update(sets[q][s])
        p = item_em(pool, n_items, start=p)
        new = [max(t, key=lambda s: set_loglik(sets[q][s], p)) for q, t in enumerate(tops)]
        if new == chosen:
            break
        chosen = new
    return chosen


def uncut_word_bits(group: str, n_items: int) -> float:
    """What an uncut word costs: the group's mean letters at log2(items) each (a letter of which nothing is known)."""
    lo, hi = GROUPS[group]
    return (lo + hi) / 2 * math.log2(n_items)


def align_pages(per_setting: list[list[Unwound]], n_items: int, uncut_bits: float, rounds: int = DESCRIPTION_ROUNDS) -> Alignment:
    """
    The page settings with the shortest description of the text (kostra_sieve.py, Alignment: why): the best common
    setting, then rounds of every page at its own best setting under the current item distribution, a round kept
    only when the whole description got shorter. Never longer than the best common setting.

    Args:
        per_setting: Every page unwound at every setting (per_setting[page][setting]).
        n_items: Items of the device's input ring.
        uncut_bits: What one uncut word costs.
        rounds: At most this many rounds after the common setting.
    """
    n = len(per_setting[0])
    own_bits = math.log2(n)
    sets = [[letter_sets(u.lines) for u in row] for row in per_setting]
    uncut = [[(u.words - u.parsed) * uncut_bits for u in row] for row in per_setting]

    def page_bits(q: int, s: int, p: dict[int, float]) -> float:
        return uncut[q][s] - set_loglik(sets[q][s], p)

    def fit(chosen: list[int], common: int, iters: int, start: dict | None = None) -> tuple[dict[int, float], float]:
        pool: Counter = Counter()
        for q, s in enumerate(chosen):
            pool.update(sets[q][s])
        p = item_em(pool, n_items, iters, start)
        return p, sum(page_bits(q, s, p) for q, s in enumerate(chosen)) + own_bits * sum(s != common for s in chosen)

    pages = len(per_setting)
    ranked = sorted(range(n), key=lambda s: fit([s] * pages, s, COMMON_RANK_ITERS)[1])
    fits = {s: fit([s] * pages, s, EM_ITERS) for s in ranked[:COMMON_REFIT]}
    common = min(fits, key=lambda s: fits[s][1])
    p, total = fits[common]
    common_total = total
    chosen = [common] * pages
    for _ in range(rounds):
        proposal, p_quick = list(chosen), p
        pool: Counter = Counter()
        for q, s in enumerate(proposal):
            pool.update(sets[q][s])
        for q in range(pages):
            best = min(range(n), key=lambda s: page_bits(q, s, p_quick) + (own_bits if s != common else 0.0))
            if best != proposal[q]:
                pool.subtract(sets[q][proposal[q]])
                pool.update(sets[q][best])
                proposal[q] = best
                p_quick = item_em(pool, n_items, QUICK_ITERS, p_quick)
        if proposal == chosen:
            break
        p_new, total_new = fit(proposal, common, EM_ITERS, p_quick)
        if total_new >= total:
            break
        chosen, p, total = proposal, p_new, total_new
    return Alignment(chosen, common, total, common_total, sum(s != common for s in chosen))


@dataclass
class Alignment:
    """The page settings align_pages chose, the common setting it started from, the description of both in bits, pages on their own setting."""

    settings: list[int]
    common: int
    bits: float
    common_bits: float
    own: int


def likelihood(histogram: Counter, pool: Counter, total: float) -> float:
    """Mean log likelihood of a histogram under the pooled one (add one half)."""
    n = sum(histogram.values())
    return sum(c * math.log((pool[x] + 0.5) / total) for x, c in histogram.items()) / n if n else -math.inf


def check(sk: Skeleton, n_pages: int = 6, seed: int = 1) -> dict:
    """
    The control of one branch: a plain text enciphered by the skeleton (random key, random page settings, the
    shape of the first pages of the form) unwound at the true page settings; every word must parse, and the true
    items must stand among the candidates of the words whose parse is unique in length. Also: whether the search
    over page settings finds the true one (or one parsing as many words).
    """
    rng = random.Random(seed)
    device = Device(sk)
    lang = plain_language()
    layout = shape(manuscript(sk.form, sk.q, sk.pf, sk.rs)[:n_pages])
    letters = plain_letters(lang, 5 * sum(sum(sum(p) for p in page) for page in layout), rng)
    key = random_key(device, letters, rng)
    settings = [rng.randrange(device.n_settings) for _ in layout]
    pages, truth = encipher(device, sk, key, letters, layout, settings, rng)
    unwinder = Unwinder(device, sk)
    known = unwinder.unwind(pages, settings)
    searched = unwinder.unwind(pages)
    flat_truth = [w for page in truth for line in page for w in line]
    flat_parse = [w for line in known.lines for w in line]
    hits = sum(1 for (_, items), parse in zip(flat_truth, flat_parse) if parse is not None and items_agree(items, parse))
    return {
        "branch": sk.name,
        "stateful": device.stateful,
        "words": known.words,
        "coverage": known.coverage,
        "items_agree": hits / max(1, len(flat_truth)),
        "search_coverage": searched.coverage,
        "settings_found": sum(a == b for a, b in zip(searched.settings, settings)) / max(1, len(settings)),
        "passed": known.coverage == 1.0,
    }


def items_agree(true_items: tuple[int, ...], parse: Parse) -> bool:
    """The true item of every non-silent letter is a candidate of the parse (same number of letters)."""
    if len(parse) != len(true_items):
        return False
    return all(cands is None or item in cands for item, cands in zip(true_items, parse))


@lru_cache(maxsize=4)
def plain_language(lang: str = PLAIN_LANG) -> Language:
    return Language(lang, "medieval")


@lru_cache(maxsize=4)
def plain_alphabet(lang: str = PLAIN_LANG) -> str:
    """Every letter of the held-out text the plain windows are cut from: the most a key ever has to place."""
    return "".join(sorted(set("".join(plain_language(lang).held_out))))


def shuffled_device(sk: Skeleton, seed: int) -> Device:
    """The null device: every ring's texts shuffled among its arcs (lamac_sito.shuffled_wheel)."""
    return Device(sk, sito.shuffled_wheel(wheel(), random.Random(seed)))


def steps(device: Device) -> range:
    """k = 0 (stateless comparison) .. N - 1; a device the turning does not touch has only k = 0."""
    return range(device.n_settings) if device.stateful else range(1)


def branches(steps_in: bool = False):
    """Every branch of the skeleton (step 1 as a stand-in), in the order of RemoteFox's hypotheses: groups 2-4 and
    ring 2 first, the 1-letter group last; pf and rs only asis and merge (see the module)."""
    for group in GROUPS_ORDER:
        for ring, cut, family, out, emit in devices():
            for turn in TURNS:
                for seam, mode, prob in seam_variants():
                    for empty in (False, True):
                        for pf, rs, q, form in itertools.product(SENT_PF, SENT_RS, ("strip", "keep"), tuple(FORMS)):
                            yield Skeleton(ring, cut, family, out, emit, turn, 1, seam, mode, prob, empty, group, pf, rs, q, form)


GROUPS_ORDER = ("word", "2-4", "2", "3", "4", "1")
READING_TAG = "_s8"  # job rows of the bench reading of 19 Oct 2026 (sh = e + s/r/d + e, open order): new names, so the queue never adopts a checkpoint of the old reading


def seam_variants() -> list[tuple[str, str, float]]:
    out = [("none", "overwrite", 1.0)]
    out += [(seam, mode, prob) for seam in ("fwd", "rev") for mode in SEAM_MODES for prob in SEAM_PROBS]
    return out


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--pages", type=int, default=2)
    p.add_argument("--every", type=int, default=25)
    args = p.parse_args()
    tables = seam_tables()
    print(f"seam pairs (last mark, start of the word after; row '-' left out): {list(tables.pairs)}")
    print(f"   fwd {tables.fwd} (no majority: {list(tables.undecided_fwd)}); rev {tables.rev} (no majority: {list(tables.undecided_rev)})")
    print("\n== devices: settings, items, items writing at some / every setting, stateful")
    for ring, cut, family, out, emit in devices():
        d = Device(Skeleton(ring, cut, family, out, emit))
        print(
            f"   {d.sk.device_name:<26} N {d.n_settings:>2}  items {d.n_items:>2}  writing {len(d.writing):>2}  always {len(d.always):>2}  {'stateful' if d.stateful else 'no state'}  longest {d.longest}"
        )
    print(f"\n== control of every {args.every}th branch (a plain text enciphered by the branch, unwound at its true settings): coverage must be 1")
    failed = passed = impossible = 0
    every = itertools.product(devices(), TURNS, seam_variants(), (False, True), GROUPS_ORDER)
    for n, ((ring, cut, family, out, emit), turn, (seam, mode, prob), empty, group) in enumerate(every):
        if n % args.every:
            continue
        sk = Skeleton(ring, cut, family, out, emit, turn, 3, seam, mode, prob, empty, group)
        try:
            r = check(sk, args.pages)
        except ValueError:
            impossible += 1
            continue
        passed += r["passed"]
        failed += not r["passed"]
        if not r["passed"]:
            print(f"   {sk.name:<70} FAILED coverage {r['coverage']:.3f}")
    print(f"passed {passed}, failed {failed}, impossible (empty no, no item writes at every setting) {impossible}")


if __name__ == "__main__":
    try:
        main()
    except ValueError as e:
        print(f"error: {e}", file=sys.stderr)
        sys.exit(1)
