"""
The inverse sieve: read the MANUSCRIPT back through a machine of the sieve's space without the key, and ask whether
the sequence it yields links word to word as a language does (RemoteFox, 24 Oct 2026: "computers do billions of
instructions a second, we cannot test one hypothesis for tens of minutes"; "just pour the voynich into it and see what
comes out"). The forward sieve (sieve_pool.py) enciphers period texts and compares statistics, ~4 min a machine; this
is one pass over the text a machine.

Why no key  a cell of the key is a SIGN of the wheel (skill voynich, canon rule 5): every item of a sign carries the
          same letter. A reader who knows the machine (program, rule, cell rule, quarter automaton) and not the key
          can still say, for every piece of a cipher word, which CELL wrote it: the reading is the plain text under
          an unknown monoalphabetic substitution of letters by cells. word_link is blind to that relabelling
          (FAKTA I162: at the true state and 0 % of the key, 21 of 23 machines read `language`; at a wrong state 5).
Reader    the codebook at (turn, quarter) is every piece any item of any cell writes there (Device.options for
          every cell: no key, so every cell), coarse (sieve_targets.coarse, the alphabet both sides of the sieve are
          compared in), indexed by the piece. The rule of turning is run as sieve_axes.Setting runs it, fed by the
          cells the reader decodes (letter count, autokey's previous cell, prevword's last unit, the automaton's
          quarter): the reader is the scribe's Setting driven by its own reading. Hidden: the turn at the start of a
          line (drivers word, letter, prevword, autokey, prevfirst, skips) or of a page (page, line); none has none,
          indicator reads it off the line's first unit (else hidden). The reader tries all 17 and keeps the one
          under which the block (line or page) reads best. Setting markers (scribe axis): none, line_first and
          word_first as state or pseudorandom, word_last pseudorandom, cut off by place as sieve_axes.Reader does
          (word_last state is not built: its sign depends on the turn after the word).
Cut       a cipher word is cut by a Viterbi over its units: a unit is either part of a piece of the codebook at
          the current context or skipped (a null of the scribe, an error, a unit no piece covers). The cost is
          lexicographic: fewest skipped units first (SKIP per unit), then the most probable cells (-log2 p(cell)).
          Pass 1 with p uniform (so: fewest pieces), pass 2 with p(cell) counted from pass 1's reading of the same
          text. Ambiguity: a word whose pass-1 optimum is reached by more than one cell sequence is ambiguous
          (homophone pieces at one context, other cuts at the same cost); its share is printed per machine. A word
          with no piece is None in the reading (it splits the line for word_link).
Measure   word_link on the reading (a word = the tuple of its cells): the excess of the plug-in MI of neighbouring
          words in a line over the in-line permutation (DRAWS), variants word, inner (cells off both edges), top;
          the raw excess, never the z (word_link.py 372-375: the null's sd has no floor). Beside it the excess over
          the seam null of word_link (a word swapped for one with the same first and last cell).
          Coverage (the share of the text's units the reader cuts into pieces, nulls and errors are skipped) and
          cover_x = coverage of the text minus coverage of the same text with the units shuffled inside every
          word (a machine that covers anything covers both; the true one covers its own text).
Null      (1) machines: the same text read by many machines of the space; a decipherment stands out of their
          distribution. (2) for the link, the seam-kept shuffle of the text itself (order_beyond_seam: every word swapped for a
          word of the same page-free pool with the same first and last coarse symbol), read by the same machine:
          what a machine finds in a text whose words carry nothing but the seam. (3) for cover_x, the text with the
          units shuffled inside the words. (4) the level of a decipherment: the true machines of the check.
Check     (check) planted machines of sieve_pool.plants() (readable, every axis value) encipher Latin and Old Czech in
          the shape of hand 2's even pages with the scribe of the model (nulls inside F = 0.3, local errors 4 %);
          the true machine is read among RANDOM machines of l2x and its CLOSE ones (same program, cell rule and
          automaton, another rule); the rank of the true machine among them by the excess.
Manuscript (manuscript) every hand 1, 2, 3 (ZL through the canon, RemoteFox's readings of f49v and f66r in place of ZL:
          corpus.use_reading("remotefox")) read by the survivors of l2x cut and a random sample of l2x.

What RemoteFox said vs what the agent added (axes, not fixed choices): RemoteFox said pour the manuscript into the
machines and look; the cell is a sign. The agent chose: the reader decodes ALL cells (no key), the coarse alphabet
of the sieve, the hidden turn chosen per line (per page for page and line) by the best reading, SKIP and the
two-pass p(cell), the marker settings above, word_link's excess as the score.

Run from data/:
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/inverse_sieve.py bench > inverse_sieve_bench_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/inverse_sieve.py check --workers 2 > inverse_sieve_check_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/inverse_sieve.py manuscript --workers 2 > inverse_sieve_manuscript_run.txt
"""

from __future__ import annotations

import sys
import json
import math
import time
import random
import argparse
import statistics
from pathlib import Path
from collections import Counter
from dataclasses import dataclass
from multiprocessing import Pool

sys.path.insert(0, str(Path(__file__).resolve().parent))
import corpus  # noqa: E402
import metrics  # noqa: E402
import word_link as wl  # noqa: E402
import sieve_axes as sx  # noqa: E402
import sieve_grammar as sg  # noqa: E402
import sieve_targets as st  # noqa: E402
import inverse_native  # noqa: E402

Word = tuple[str, ...]
Page = list[list[Word]]

SKIP = 64.0
DRAWS = 10
STEPS = sg.STEPS
VARIANTS = ("word", "inner", "top")
LINK_VARIANTS = ("word", "inner")
RANKED = LINK_VARIANTS + ("cover", "cover_x")
READER_MARKERS = (("none", "state"), ("line_first", "state"), ("line_first", "pseudorandom"), ("word_first", "state"), ("word_first", "pseudorandom"), ("word_last", "pseudorandom"))
LINE_BLOCK = ("word", "letter", "prevword", "autokey", "prevfirst", "indicator")
PAGE_BLOCK = ("page", "line")
CHECK_LANGUAGES = ("latin", "oldczech")
CHECK_PLANTS = 8
CHECK_RANDOM = 300
CHECK_CLOSE = 40
CHECK_F = 0.3
CHECK_PAGES = 12
SEED = 24


def main() -> None:
    args = parse_args()
    if args.command == "bench":
        bench(args)
    elif args.command == "check":
        check(args)
    else:
        manuscript(args)


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    sub = p.add_subparsers(dest="command", required=True)
    b = sub.add_parser("bench")
    b.add_argument("--machines", type=int, default=20)
    b.add_argument("--python", type=int, default=2)
    c = sub.add_parser("check")
    c.add_argument("--workers", type=int, default=2)
    c.add_argument("--plants", type=int, default=CHECK_PLANTS)
    c.add_argument("--random", type=int, default=CHECK_RANDOM)
    c.add_argument("--close", type=int, default=CHECK_CLOSE)
    c.add_argument("--pages", type=int, default=CHECK_PAGES)
    c.add_argument("--unit", default=None, help="the scribe's unit C for every plant (default: the plant's own)")
    m = sub.add_parser("manuscript")
    m.add_argument("--workers", type=int, default=2)
    m.add_argument("--random", type=int, default=300)
    m.add_argument("--survivors", default="sieve_pool_survivors.txt")
    m.add_argument("--hands", default="123")
    return p.parse_args()


@dataclass
class Reading:
    """A text read back by one machine: lines of words (a tuple of cells, None for a word without a piece)."""

    lines: list[list[tuple[int, ...] | None]]
    skipped: int
    units: int
    ambiguous: int
    words: int

    @property
    def coverage(self) -> float:
        return 1 - self.skipped / max(1, self.units)

    @property
    def ambiguity(self) -> float:
        return self.ambiguous / max(1, self.words)


class Codebook:
    """Every piece any cell writes at (turn, quarter), coarse, by its first symbol: (piece, cells, first unit, last unit)."""

    def __init__(self, device: sx.Device, core: sx.Core) -> None:
        self.quarters = 4 if core.graph != "none" else 1
        self.cells = len(device.cells)
        self.books: list[dict[str, list[tuple[Word, tuple[int, ...], str, str]]]] = []
        for t in range(STEPS):
            for q in range(self.quarters):
                pieces: dict[Word, dict[int, tuple[str, str]]] = {}
                for c in range(self.cells):
                    for raw in sorted(device.options(c, t, q, core)):
                        pieces.setdefault(st.coarse(tuple(raw)), {}).setdefault(c, (raw[0], raw[-1]))
                first: dict[str, list] = {}
                for piece, cells in pieces.items():
                    any_cell = next(iter(cells.values()))
                    first.setdefault(piece[0], []).append((piece, tuple(sorted(cells)), any_cell[0], any_cell[1]))
                self.books.append(first)

    def at(self, turn: int, quarter: int) -> dict[str, list[tuple[Word, tuple[int, ...], str, str]]]:
        return self.books[turn * self.quarters + (quarter if self.quarters > 1 else 0)]


class Reader:
    """A machine (core) reading coarse text back into cells, without the key; marker = the scribe's marker setting."""

    def __init__(self, core: sx.Core, marker: tuple[str, str] = ("none", "state"), device: sx.Device | None = None) -> None:
        self.core = core
        self.device = device or sx.Device(sg.wheel(), core.program)
        self.book = Codebook(self.device, core)
        self.marker, self.marker_mode = marker
        self.pseudo = self.marker_mode == "pseudorandom"
        self.base, self.skip_kind, self.every, spec = sx.driver_parts(core.driver)
        self.shift = sx.shift_of(spec, core.step) if self.skip_kind else 0
        self.graph = sx.GRAPHS[core.graph]
        self.char_q = self.graph is not None and core.trigger == "char"
        self.row = [st.coarse(tuple(sx.row_sign(p))) for p in range(STEPS)]
        self.row_place = {s: sg.row_place(s) for s in sg.ROW_SIGNS}
        self.logp = [0.0] * self.book.cells

    def read(self, pages: list[Page]) -> Reading:
        """Two passes: p(cell) from the first reading, then the reading with it."""
        self.logp = [1.0] * self.book.cells
        first = self.read_pass(pages)
        counts = Counter(c for line in first.lines for w in line if w for c in w)
        total = sum(counts.values()) + self.book.cells
        self.logp = [-math.log2((counts[c] + 1) / total) for c in range(self.book.cells)]
        second = self.read_pass(pages)
        second.ambiguous, second.words = first.ambiguous, first.words
        return second

    def read_pass(self, pages: list[Page]) -> Reading:
        out = Reading([], 0, 0, 0, 0)
        for page in pages:
            quarter = 0
            if self.base in PAGE_BLOCK or self.base == "none":
                hs = [0] if self.base == "none" else range(STEPS)
                best = None
                for h in hs:
                    q = quarter
                    got = []
                    cost = 0.0
                    for line_no, line in enumerate(page):
                        r, c, q = self.read_line(line, (h + self.core.step * line_no) % STEPS, q, line_no == 0)
                        got.append(r)
                        cost += c
                    if best is None or cost < best[0]:
                        best = (cost, got)
                for r in best[1]:
                    add(out, r)
                continue
            for line_no, line in enumerate(page):
                best = None
                for h in self.line_hypotheses(line):
                    r, c, q = self.read_line(line, h, quarter, line_no == 0)
                    if best is None or c < best[1]:
                        best = (r, c, q)
                add(out, best[0])
                quarter = best[2]
        return out

    def line_hypotheses(self, line: list[Word]) -> range | list[int]:
        if self.base == "indicator" and line and line[0] and line[0][0] in self.row_place:
            return [self.row_place[line[0][0]]]
        return range(STEPS)

    def read_line(self, line: list[Word], line_turn: int, quarter: int, page_start: bool) -> tuple[Reading, float, int]:
        """One line from its turn; the reading, its cost and the automaton's quarter after it."""
        k = self.core.step
        words = list(line)
        if self.base == "indicator" and words and words[0] and words[0][0] in self.row_place:
            words[0] = words[0][1:]
        if self.graph is not None and (self.core.trigger in ("char", "word") or page_start):
            quarter = 0
        if self.marker == "line_first" and words and words[0]:
            if self.pseudo:
                if words[0][0] in self.row_place:
                    line_turn = self.row_place[words[0][0]]
                words[0] = words[0][1:]
        s = LineState(line_turn)
        r = Reading([[]], 0, 0, 0, 0)
        cost = 0.0
        last_cell = 0
        for word_no, w in enumerate(words):
            s.word_no = word_no
            if s.forced is not None:
                s.reset(s.forced)
                s.forced = None
            elif self.marker == "word_first" and self.pseudo and w:
                if w[0] in self.row_place:
                    s.reset(self.row_place[w[0]])
                w = w[1:]
            elif self.base == "none":
                s.turn = s.line_turn if (self.marker == "line_first" and self.pseudo) else 0
            elif self.base == "page":
                s.turn = s.line_turn
            elif self.base in ("word", "indicator"):
                s.turn = (s.line_turn + k * word_no) % STEPS
            elif self.base == "autokey":
                s.turn = s.line_turn
            elif self.base in ("prevword", "prevfirst"):
                prev = s.prev_last if self.base == "prevword" else s.prev_first
                place = self.device.places.get(prev) if prev is not None else None
                if place is not None:
                    s.turn = (place + k) % STEPS
            if self.skip_kind == "w" and word_no and word_no % self.every == 0:
                s.off += self.shift
            if self.marker in ("line_first", "word_first") and not self.pseudo and (self.marker == "word_first" or word_no == 0):
                sign = self.row[self.current(s, None, 0)]
                if w[: len(sign)] == sign:
                    w = w[len(sign) :]
            if self.marker == "word_last" and self.pseudo and w:
                if w[-1] in self.row_place:
                    s.forced = self.row_place[w[-1]]
                w = w[:-1]
            cells, firsts, c, skipped, ties, quarter = self.cut(w, s, quarter)
            cost += c
            r.skipped += skipped
            r.units += len(w)
            r.words += 1
            r.ambiguous += ties
            if cells:
                r.lines[0].append(tuple(cells))
                s.letter_no += len(cells)
                s.prev_first, s.prev_last = firsts
                last_cell = cells[-1]
            else:
                r.lines[0].append(None)
                if w:
                    s.prev_last, s.prev_first = w[-1], w[0]
            if self.graph is not None and self.core.trigger == "word":
                quarter = self.fire(quarter, last_cell)
        if self.graph is not None and self.core.trigger == "line":
            quarter = self.fire(quarter, last_cell)
        return r, cost, quarter

    def fire(self, quarter: int, cell: int) -> int:
        succ = self.graph[quarter]
        return succ[cell % len(succ)]

    def current(self, s: LineState, prev_cell: int | None, n: int) -> int:
        """The turn of the word's letter n (after the cell prev_cell), as sieve_axes.Setting.current."""
        if self.base == "letter":
            t = s.letter_base + self.core.step * (s.letter_no + n)
        elif self.base == "autokey" and prev_cell is not None:
            t = self.device.cell_place[prev_cell] + self.core.step
        else:
            t = s.turn
        return (t + s.off) % STEPS

    def cut(self, w: Word, s: LineState, quarter: int) -> tuple[list[int], tuple[str, str], float, int, int, int]:
        """
        The Viterbi cut of one word: its cells, (first unit, last unit) of its pieces, cost, skipped units, 1 when
        the optimum is reached by more than one cell sequence, the quarter after it.
        """
        n_units = len(w)
        autokey = self.base == "autokey"
        letter = self.base == "letter"
        spread = autokey or self.char_q
        # a state: (letters so far mod 17 [letter], previous cell [autokey], quarter [char trigger]) at a position
        layers: list[dict[tuple, list]] = [{} for _ in range(n_units + 1)]
        layers[0][(0, -1, quarter)] = [0.0, 0, None, -1, "", "", False]
        for pos in range(n_units):
            for key, (cost, skipped, *_rest) in layers[pos].items():
                n, prev, q = key
                relax(layers[pos + 1], key, [cost + SKIP, skipped + 1, (pos, key), -1, "", "", False])
                turn = self.current(s, prev if prev >= 0 else None, n)
                for piece, cells, fu, lu in self.book.at(turn, q).get(w[pos], ()):
                    e = pos + len(piece)
                    if e > n_units or w[pos:e] != piece:
                        continue
                    if spread:
                        options = cells
                        tie = False
                    else:
                        c = min(cells, key=lambda x: self.logp[x])
                        options = (c,)
                        tie = sum(self.logp[x] == self.logp[c] for x in cells) > 1
                    for c in options:
                        nq = self.fire(q, c) if self.char_q else q
                        nk = ((n + 1) % STEPS if letter else 0, c if autokey else -1, nq)
                        relax(layers[e], nk, [cost + self.logp[c], skipped, (pos, key), c, fu, lu, tie])
        ends = layers[n_units]
        end = min(ends, key=lambda k: ends[k][0])
        cost, skipped = ends[end][0], ends[end][1]
        ambiguous = sum(1 for v in ends.values() if abs(v[0] - cost) < 1e-9) > 1
        cells: list[int] = []
        first = last = ""
        node = ends[end]
        while node[2] is not None:
            _, _, (pos, key), c, fu, lu, tie = node
            ambiguous = ambiguous or tie
            if c >= 0:
                cells.append(c)
                first = fu
                if not last:
                    last = lu
            node = layers[pos][key]
        cells.reverse()
        return cells, (first, last), cost, skipped, int(ambiguous), end[2]


def relax(layer: dict[tuple, list], key: tuple, value: list) -> None:
    """Keep the cheaper way into a state; an equal cost by another way marks the state ambiguous."""
    old = layer.get(key)
    if old is None or value[0] < old[0] - 1e-9:
        layer[key] = value
    elif abs(value[0] - old[0]) < 1e-9 and value[2] != old[2]:
        old[6] = True


class LineState:
    """The reader's copy of sieve_axes.Setting through one line."""

    def __init__(self, line_turn: int) -> None:
        self.line_turn = self.turn = self.letter_base = line_turn
        self.letter_no = 0
        self.off = 0
        self.forced: int | None = None
        self.prev_last: str | None = None
        self.prev_first: str | None = None
        self.word_no = 0

    def reset(self, turn: int) -> None:
        self.turn = self.letter_base = turn
        self.letter_no = 0
        self.off = 0


def add(out: Reading, r: Reading) -> None:
    out.lines.extend(r.lines)
    out.skipped += r.skipped
    out.units += r.units
    out.ambiguous += r.ambiguous
    out.words += r.words


def measure(reader: Reader, text: Text, seed: int = 0, native: bool | None = None) -> dict[str, float]:
    """
    The reading of `text` by `reader` (two passes) and its link: the raw excess of the MI of neighbouring words over
    the in-line permutation (DRAWS, xoshiro256** from `seed`), whole words and inner parts; coverage and ambiguity.
    Native when the library loads (native=None) or when asked; the Python path gives the same numbers bit for bit.
    """
    use_native = inverse_native.LIB is not None if native is None else native
    if use_native:
        nat = inverse_native.NativeReader(reader, text)
        first = nat.read([1.0] * reader.book.cells)
        logp = cell_logp(first.cells_counts(), reader.book.cells)
        second = nat.read(logp)
        out = {v: second.link(i, DRAWS, seed) for i, v in enumerate(LINK_VARIANTS)}
        return {**out, "cover": second.coverage, "amb": first.ambiguity}
    reading = reader.read(text.pages)
    out = {v: link_excess(reading.lines, i, DRAWS, seed) for i, v in enumerate(LINK_VARIANTS)}
    return {**out, "cover": reading.coverage, "amb": reading.ambiguity}


def cell_logp(counts: list[int], n_cells: int) -> list[float]:
    """-log2 p(cell) with add-one counts: pass 2's price of a cell."""
    total = sum(counts) + n_cells
    return [-math.log2((counts[c] + 1) / total) for c in range(n_cells)]


def link_excess(lines: list[list[tuple[int, ...] | None]], variant: int, draws: int, seed: int) -> float:
    """
    The Python twin of inverse_native.c in_tokens + in_link: MI of neighbouring tokens in runs of a line (cut at
    None) minus the mean MI of `draws` in-line permutations; None when there is no pair.
    """
    keys: list[int] = []
    segments: list[tuple[int, int]] = []
    for line in lines:
        run = 0
        for w in line:
            if not w:
                if run:
                    segments.append((len(keys) - run, len(keys)))
                    run = 0
                continue
            keys.append(word_key(w) if variant == 0 else (word_key(w[1:-1]) if len(w) > 2 else 0))
            run += 1
        if run:
            segments.append((len(keys) - run, len(keys)))
    rank = {k: i for i, k in enumerate(sorted(set(keys)))}
    tok = [rank[k] for k in keys]
    observed = plug_in_mi(tok, segments)
    if observed is None:
        return None
    rng = Xoshiro(seed)
    perm = list(tok)
    total = 0.0
    for _ in range(draws):
        for a, b in segments:
            for i in range(b - a - 1, 0, -1):
                j = rng.next() % (i + 1)
                perm[a + i], perm[a + j] = perm[a + j], perm[a + i]
        total += plug_in_mi(perm, segments)
    return observed - total / draws


MASK64 = (1 << 64) - 1


def word_key(cells: tuple[int, ...]) -> int:
    k = len(cells)
    for c in cells:
        k = (k * 131 + c + 1) & MASK64
    return k


def plug_in_mi(tok: list[int], segments: list[tuple[int, int]]) -> float | None:
    """(sum c log c - sum l log l - sum r log r) / n + log2 n over the sorted runs, as inverse_native.c mi()."""
    pairs = sorted((tok[i] << 32) | tok[i + 1] for a, b in segments for i in range(a, b - 1))
    n = len(pairs)
    if not n:
        return None
    left = sorted(p >> 32 for p in pairs)
    right = sorted(p & 0xFFFFFFFF for p in pairs)
    xlog = inverse_native.xlog_table(n)
    return (runs(pairs, xlog) - runs(left, xlog) - runs(right, xlog)) / n + inverse_native.log2_table(n)[n]


def runs(values: list[int], xlog: list[float]) -> float:
    s = 0.0
    i = 0
    while i < len(values):
        j = i + 1
        while j < len(values) and values[j] == values[i]:
            j += 1
        s += xlog[j - i]
        i = j
    return s


class Xoshiro:
    """xoshiro256** seeded by splitmix64, as in_link's generator (the caller passes the four words)."""

    def __init__(self, seed: int) -> None:
        self.s = inverse_native.seed_words(seed)

    def next(self) -> int:
        s = self.s
        r = (rotl((s[1] * 5) & MASK64, 7) * 9) & MASK64
        t = (s[1] << 17) & MASK64
        s[2] ^= s[0]
        s[3] ^= s[1]
        s[1] ^= s[2]
        s[0] ^= s[3]
        s[2] ^= t
        s[3] = rotl(s[3], 45)
        return r


def rotl(x: int, k: int) -> int:
    return ((x << k) | (x >> (64 - k))) & MASK64


@dataclass
class Text:
    """A coarse text (pages of lines of words) and its arrays for the native reader."""

    pages: list[Page]

    @property
    def words(self) -> int:
        return sum(len(line) for p in self.pages for line in p)


def seam_shuffled(pages: list[Page], rng: random.Random) -> list[Page]:
    """Every word swapped for a word of the text with the same first and last coarse symbol (the seam kept)."""
    pools: dict[tuple, list[Word]] = {}
    for page in pages:
        for line in page:
            for w in line:
                pools.setdefault((w[0], w[-1]), []).append(w)
    for pool in pools.values():
        rng.shuffle(pool)
    return [[[pools[(w[0], w[-1])].pop() for w in line] for line in page] for page in pages]


def unit_shuffled(pages: list[Page], rng: random.Random) -> list[Page]:
    """Every word's units permuted inside the word: the words' lengths and symbols kept, the pieces broken."""
    return [[[tuple(rng.sample(w, len(w))) for w in line] for line in page] for page in pages]


def bench(args: argparse.Namespace) -> None:
    corpus.use_reading("remotefox")
    text = Text(st.manuscript(metrics.STACKS["bucket"], "2", False))
    space = sx_space()
    rng = random.Random(SEED)
    print(f"backend: {inverse_native.BACKEND}")
    t_book = t_native = t_python = 0.0
    for i in range(args.machines):
        core = space.core_at(rng.randrange(space.size))
        t0 = time.perf_counter()
        reader = Reader(core)
        t1 = time.perf_counter()
        a = measure(reader, text, native=inverse_native.LIB is not None)
        t2 = time.perf_counter()
        t_book += t1 - t0
        t_native += t2 - t1
        line = f"  {core}: cover {a['cover']:.3f} amb {a['amb']:.3f} word {fmt(a['word'])} inner {fmt(a['inner'])}  codebook {t1 - t0:.3f} s, measure {t2 - t1:.3f} s"
        if i < args.python:
            b = measure(reader, text, native=False)
            t_python += time.perf_counter() - t2
            line += f", python {time.perf_counter() - t2:.2f} s, {'same' if a == b else 'DIFFERENT'}"
        print(line, flush=True)
    print(f"hand 2, {text.words} words: codebook {t_book / args.machines:.3f} s, measure ({inverse_native.BACKEND.split()[0]}: two readings + link of word and inner, {DRAWS} draws each) {t_native / args.machines:.4f} s a machine" + (f"; python {t_python / args.python:.2f} s" if args.python else ""))


def fmt(x: float | None) -> str:
    return "None" if x is None else f"{x:+.4f}"


def sx_space():
    import sieve_pool

    return sieve_pool.Space("l2x")


def plant_text(core: sx.Core, scribe: sx.Scribe, group: str, seed: int, pages: int, f: float = CHECK_F) -> list[Page]:
    device = sx.Device(sg.wheel(), core.program)
    rng = random.Random(seed)
    shape = sx.shape("2")[:pages]
    text: list[Page] = []
    page: Page = []
    line: list[Word] = []
    for kind, value in sx.walk(device, core, scribe, group, rng, shape, f, sx.ERRORS, clean=False):
        if kind == "word":
            line.append(value)
        elif kind == "line":
            page.append(line)
            line = []
        elif kind == "page":
            text.append(page)
            page = []
    return text


def parity_cases() -> list[tuple[sx.Core, tuple[str, str], Text]]:
    """The planted machines of sieve_pool (every axis value), each on its own short text, and a random core of l2x on it with a marker setting of the reader."""
    import sieve_pool

    space = sieve_pool.Space("l2x")
    rng = random.Random(3)
    cases = []
    for i, (core, scribe, _) in enumerate(sieve_pool.plants()):
        marker = (scribe.marker, scribe.marker_mode)
        if marker not in READER_MARKERS:
            marker = ("none", "state")
        scribe = sx.Scribe(scribe.unit, "inside", "update", "none", scribe.marker, scribe.marker_mode)
        text = Text(plant_text(core, scribe, "latin", rng.randrange(2**31), 2))
        cases.append((core, marker, text))
        cases.append((space.core_at(rng.randrange(space.size)), READER_MARKERS[i % len(READER_MARKERS)], text))
    return cases


TEXTS: dict[int, Text] = {}


def score_job(job: tuple) -> list[dict]:
    """Measure the cores of a job on the texts TEXTS[text_id] for every text_id of the job (set before the pool forks), one codebook a core."""
    text_ids, cores, marker, seed = job
    out = []
    for core_text in cores:
        reader = Reader(sx.parse_core(core_text), marker)
        for text_id in text_ids:
            t0 = time.perf_counter()
            m = measure(reader, TEXTS[text_id], seed)
            out.append({"text": text_id, "core": core_text, **m, "sec": time.perf_counter() - t0})
    return out


def run_jobs(jobs: list[tuple], workers: int) -> list[dict]:
    with Pool(workers) as pool:
        return [r for rs in pool.imap(score_job, jobs) for r in rs]


def chunks(xs: list, n: int) -> list[list]:
    return [xs[i : i + n] for i in range(0, len(xs), n)]


def check(args: argparse.Namespace) -> None:
    import sieve_pool

    space = sieve_pool.Space("l2x")
    rng = random.Random(SEED)
    plants = [p for p in sieve_pool.plants() if (p[1].marker, p[1].marker_mode) in READER_MARKERS]
    plants = rng.sample(plants, min(args.plants, len(plants)))
    print(f"CHECK of the inverse sieve ({inverse_native.BACKEND}): {len(plants)} planted machines (sieve_pool.plants, every axis value), languages {', '.join(CHECK_LANGUAGES)}, hand 2's shape, first {args.pages} pages, nulls inside F {CHECK_F}, local errors {sx.ERRORS:.0%}")
    print(f"  candidates a text: the true machine, {args.random} random cores of l2x, {args.close} close ones (same program, cell rule, automaton; another rule of turning); the reader with the plant's marker setting")
    print("PREDICTION (written before the numbers of this run, 24 Oct 2026, after a first run in which the excess of word, inner and top")
    print("  never put the true machine first in 8 texts of 12 pages, units group and syllable): with the whole even pages of hand 2 the link of")
    print("  whole words still does not put it first for C group / syllable, and does for C word in most texts; cover_x (coverage of the text")
    print("  minus coverage of the same text with the units shuffled inside the words) puts it first or tied only with machines that write")
    print("  the same pieces (rule-blind programs, the indicator) in most texts; coverage alone does not (generic machines cover anything).")
    meta = {}
    jobs = []
    kinds: dict[tuple[int, str], str] = {}
    for pi, (core, scribe, name) in enumerate(plants):
        scribe = sx.Scribe(args.unit or scribe.unit, "inside", "update", "none", scribe.marker, scribe.marker_mode)
        rules = [r for r in space.rules if r != (core.driver, core.step)]
        close = [str(sx.Core(core.program, d, k, core.cell, core.graph, core.trigger, core.control)) for d, k in rng.sample(rules, min(args.close, len(rules)))]
        randoms = [str(space.core_at(rng.randrange(space.size))) for _ in range(args.random)]
        marker = (scribe.marker, scribe.marker_mode)
        for group in CHECK_LANGUAGES:
            text_id = len(TEXTS)
            TEXTS[text_id] = Text(plant_text(core, scribe, group, rng.randrange(2**31), args.pages))
            TEXTS[-1 - text_id] = Text(unit_shuffled(TEXTS[text_id].pages, rng))
            meta[text_id] = (group, str(core), str(scribe), TEXTS[text_id].words)
            for kind, cands in (("true", [str(core)]), ("close", close), ("random", randoms)):
                for c in cands:
                    kinds.setdefault((text_id, c), kind)
                jobs += [((text_id, -1 - text_id), part, marker, SEED) for part in chunks(cands, 20)]
    t0 = time.perf_counter()
    both = run_jobs(jobs, args.workers)
    shuffled = {(-1 - r["text"], r["core"]): r["cover"] for r in both if r["text"] < 0}
    results = [r for r in both if r["text"] >= 0]
    for r in results:
        r["kind"] = kinds[(r["text"], r["core"])]
        r["cover_x"] = r["cover"] - shuffled[(r["text"], r["core"])]
    secs = [r["sec"] for r in results]
    print(f"  {len(results)} readings in {time.perf_counter() - t0:.0f} s, {statistics.fmean(secs):.3f} s a reading (median {statistics.median(secs):.3f})")
    for measure_name in RANKED:
        print(f"\n  RANK of the true machine by the excess of {measure_name} (1 = first; ties count against the true one):")
        firsts = firsts_tied = 0
        for text_id, (group, core_text, scribe, words) in meta.items():
            rows = [r for r in results if r["text"] == text_id]
            val = lambda r: r[measure_name] if r[measure_name] is not None else -math.inf  # noqa: E731
            true = next(r for r in rows if r["kind"] == "true")
            others = [r for r in rows if r["kind"] != "true"]
            ranks = {k: 1 + sum(val(r) >= val(true) for r in others if r["kind"] == k) for k in ("close", "random")}
            all_rank = 1 + sum(val(r) >= val(true) for r in others)
            strict = 1 + sum(val(r) > val(true) for r in others)
            firsts += all_rank == 1
            firsts_tied += strict == 1
            top = sorted(others, key=val, reverse=True)
            print(f"   {group:8} {core_text} [{scribe}] ({words} words): true {val(true):+.4f} cover {true['cover']:.2f} amb {true['amb']:.2f}; rank {ranks['close']}/{1 + sum(r['kind'] == 'close' for r in others)} close, {ranks['random']}/{1 + sum(r['kind'] == 'random' for r in others)} random, {all_rank}/{len(rows)} all ({strict} counting only the strictly better); best other {val(top[0]):+.4f} ({top[0]['kind']}), 10th {val(top[min(9, len(top) - 1)]):+.4f}, median {statistics.median(val(r) for r in others):+.4f}")
        print(f"   first among all in {firsts} of {len(meta)} texts, first or tied in {firsts_tied}")
    Path("inverse_sieve_check_records.jsonl").write_text("".join(json.dumps(r) + "\n" for r in results))


def survivor_cores(path: str) -> list[str]:
    if not Path(path).exists():
        return []
    return [" | ".join(line.split(" | ")[:4]) for line in Path(path).read_text().splitlines() if line.strip()]


def manuscript(args: argparse.Namespace) -> None:
    corpus.use_reading("remotefox")
    space = sx_space()
    rng = random.Random(SEED + 1)
    survivors = survivor_cores(args.survivors)
    randoms = [str(space.core_at(rng.randrange(space.size))) for _ in range(args.random)]
    print(f"MANUSCRIPT through the inverse sieve ({inverse_native.BACKEND}); text: ZL through the canon (coarse), RemoteFox's readings of f49v and f66r in place of ZL; stack bucket")
    print(f"  machines: {len(survivors)} survivors of the sieve ({args.survivors}), {len(randoms)} random cores of l2x; reader marker none")
    print("  link: excess on the text minus the excess on the seam-kept shuffle of the hand (every word swapped for one with the same first and last")
    print("  symbol) read by the same machine; cover_x: coverage of the text minus coverage of the text with the units shuffled inside the words")
    for hand in args.hands:
        pages = st.manuscript(metrics.STACKS["bucket"], hand, False)
        TEXTS.clear()
        TEXTS[0] = Text(pages)
        TEXTS[1] = Text(seam_shuffled(pages, random.Random(SEED + int(hand))))
        TEXTS[2] = Text(unit_shuffled(pages, random.Random(SEED + 10 * int(hand))))
        cores = survivors + randoms
        jobs = [((0, 1, 2), part, ("none", "state"), SEED) for part in chunks(cores, 20)]
        t0 = time.perf_counter()
        results = run_jobs(jobs, args.workers)
        by = {(r["text"], r["core"]): r for r in results}
        print(f"\n  HAND {hand}: {TEXTS[0].words} words, {len(results)} readings in {time.perf_counter() - t0:.0f} s")
        score_of = {
            "word": lambda c: diff(by[(0, c)]["word"], by[(1, c)]["word"]),
            "inner": lambda c: diff(by[(0, c)]["inner"], by[(1, c)]["inner"]),
            "cover": lambda c: by[(0, c)]["cover"],
            "cover_x": lambda c: by[(0, c)]["cover"] - by[(2, c)]["cover"],
        }
        for kind, group in (("survivor", survivors), ("random", randoms)):
            for v, f in score_of.items():
                xs = [x for x in (f(c) for c in group) if x is not None]
                print(f"   {kind:8} {v:7}: " + " / ".join(f"{x:+.4f}" for x in quantiles(xs)) + f"   (min / q10 / median / q90 / max, n {len(xs)})")
        for v, f in score_of.items():
            rows = sorted(((f(c), c) for c in cores if f(c) is not None), reverse=True)
            xs = [x for x, _ in rows]
            med = statistics.median(xs)
            mad = statistics.median(abs(x - med) for x in xs) or 1e-9
            print(f"   top 5 by {v} (z by median/MAD over the {len(rows)} machines):")
            for x, c in rows[:5]:
                r = by[(0, c)]
                print(f"     {x:+.4f} (z {(x - med) / (1.4826 * mad):+.1f})  link word {fmt(r['word'])} inner {fmt(r['inner'])} cover {r['cover']:.3f} amb {r['amb']:.2f}  {'survivor' if c in survivors else 'random'}  {c}")
    print("\n  reference: the level of a decipherment (true machines on plants of the shape of hand 2) is in inverse_sieve_check_run.txt")


def diff(a: float | None, b: float | None) -> float | None:
    return None if a is None or b is None else a - b


def quantiles(xs: list[float]) -> list[float]:
    if not xs:
        return [math.nan] * 5
    s = sorted(xs)
    return [s[0], s[len(s) // 10], s[len(s) // 2], s[(9 * len(s)) // 10], s[-1]]


if __name__ == "__main__":
    main()
