"""
A soft constraint solver over the wheel of f57v (RemoteFox, 21 Oct 2026: describe what is in the text as constraints,
run it over the wheel and let the setting fall out). Every constraint has a weight, a slip of the scribe only costs
likelihood: the scribe is a person without compute, few steps a sign, small turns, errors of copying, and the solver
never expects 100 %.

Question  Is there a position on the wheel under every word of a line, moving k places a word, starting again on every
          line, such that the frames of the words show what stands on the wheel there? Which k, which start, which
          turn of the inner wheel?
Model     a hidden Markov model per piece of writing (a line, or the part of a line on one side of a drawing; A35).
          State: a position s on ring 2, the row of seventeen four times (68 states, place x quarter); --states 17 is
          the narrowing to the place alone (the hidden position of seam_row_step.py). Positions: 0 is the state
          before the first word (the extra sign in front of the line is shown there), 1 .. n the words, n + 1 the
          state after the last word (shown by the last unit of the word before it when --back next).
          Transition s -> s + k with weight w_k, s + k - 1 and s + k + 1 (a slip of a click), s + 2k (a word left out)
          and a jump to pi (anything else); the weights, pi and the start pi0 learned by EM (Baum-Welch). k is a
          parameter, scanned 0 .. states - 1; the free model (every word a jump, positions independent) is the
          reference of every k.
          Heads (what a word shows): F the first unit of its front frame, L the last unit of its back frame
          (variants Bs, Bo; own = shown by the state of the word, next = by the state after it, the seam as the
          imprint of the wheel), S the extra sign in front of the line. The frames are cut as lamac_ramstav cuts a
          word (imported, its default Reading): the core runs from the first to the last gallows or bench with the
          runs of e beside it, a word without one has its first run of e as the core, without that it is all front
          frame; an empty frame is a sign of its own (EMPTY), which the wheel shows where its item has an empty frame.
          --unit word reads the first and the last unit of the whole word instead. Emission A (free): every state its own learned distribution of the
          head's units; nothing ties it to the wheel, it is the check of how much a free HMM does alone. Emission
          B (bound to the wheel): with weight lam_c a unit that the wheel shows at the state in channel c, else a
          background unit b. Channels: row (the sign of ring 2 at s), ring1 (the item of ring 1 on the same ray,
          outer wheel), ring3 and ring4 (the item of the inner wheel on the same ray after a turn of r clicks of
          360/68 degrees; stage 2 only). An item of a ring is cut into frames as a word is and shows its front to F,
          its back to L; a sign of the row is shown whole to every head. Which written
          unit shows a sign is m(unit | sign), learned, but only on the support the canon gives (a sign x may be
          shown by a unit whose wheel reading starts with x for F and S, ends with x for L).
Stages    1: row and ring1, every k; sieve: every k x every turn r, the stage 1 fit of k with ring3 and ring4 added
          at weight SCREEN_INNER each, forward only (stage 1 alone is blind to what the inner wheel writes: at F = 0.3
          the planted k ranked below the top 3 of stage 1); 2: the --top best k of the sieve times every turn r with
          ring3 and ring4 added, refitted, each r with its own free model; page turn: the stage 2 likelihoods of every piece mixed over r per page
          with the parameters of the global fit (an approximation of "every page its own turn"; no EM per page).
Measure   bits per word (all heads); gain = bits of the free model - bits of the model with k. The statistic of a
          text is the best gain over its family (stage 1: over k; stage 2: over k x r; page turn: over k): the same
          maximum is taken on every null, so the scan over k x start x turn is paid for as in s3 (a candidate is an
          outlier against the distribution of its own family).
Nulls     the same code on (a) words dealt again inside every piece; (b) holds the seam: words dealt among the places
          of the page whose word before has the same last unit (or none) and whose own word has the same last unit,
          so that the sequence of last units and the table last -> next first stay exactly; (c) holds the place in
          the piece and the page: words dealt among the places of the page with the same place in the piece;
          (d) the wheel with its items shuffled: the 17 places of the row permuted (one permutation for the four
          quarters, so the four copies stay copies), the items of rings 1, 3, 4 dealt among their arcs; 19 of them.
          A finding = the real wheel above all 19 shuffled wheels AND the manuscript above every draw of (b) and (c).
Control   the plant in the shape of the manuscript (check): lines of the manuscript (hand, form, words, letters as they
          are) whose first units (or front and back units: --plant frames) are rewritten by the machine "position
          on the wheel + step k a word, start again on every line" for a share F of the words, with the slips of a
          scribe (step k - 1 or k + 1, SLIP each; a word left out, OMIT: the next stands two steps on; a wrong unit,
          COPY). The start: the same position (the line of the start) for START_SHARE of the lines, anywhere else.
          The planted unit: the sign of the row or the front of the inner ring's item on the ray after the planted
          turn, whichever the wheel has there, written by a unit the canon allows, as often as the manuscript writes
          it. F = 0.3 and 0.5. The solver must find k, the start and the turn, the real wheel must beat the shuffled
          ones and the plant must beat nulls (b) and (c) of itself. The prediction is printed before any number.
Repeat    after the fit the best model writes texts of the manuscript's shape and the tables of the text are counted on
          them and on the manuscript: e at the start of the line, the a family at its end (I95), k against t by the
          place (I96), the seam (I90: last unit -> next first unit, bits), the extra sign -> first unit (I99, bits),
          the front frames o l d r in order on neighbouring words (ring 3).
Merged    nothing beyond the canon: k and t apart, p and f apart (--merge-pf merges them), the a family one unit, q
          kept (--q-strip reads the unit after it). r stands at place 4 only (place 12 is read r? and is uncertain;
          --r-twelve puts r there too), v x 169 170 171 172 are signs the book does not write: a state there shows
          nothing in the row channel.
Reading   only in the alphabet of the wheel: canon_alphabet.unit_readings (ch -> e e, a bench gallows and sh as
          e + X + e in every order as alternatives, sh with s r d, bare c before a gallows as the begun bench,
          g -> m, bare h -> e, j -> d, b -> i n, u -> an) on the words of the forms of corpus.py (metrics.STACKS),
          never the merged layer.

Run from data/:
  check (the plant, in parts that fit a try; the parts print RESULT lines, check-summary joins them):
    PYTHONPATH=../scripts uv run --project .. python ../scripts/solver_kolo.py check --f 0.5 --texts plant wheel0-18 seam0-2 place0-2
    PYTHONPATH=../scripts uv run --project .. python ../scripts/solver_kolo.py check-summary try/solverkolo_check_*.txt > solver_kolo_check_run.txt
  manuscript (pool jobs, data/solverkolo_jobs.txt: one text a job, stage 1 with the sieve, then each of the TOP k of
  stage 2 as its own job reading stage 1's checkpoint from the store; then summary joins the pieces):
    PYTHONPATH=../scripts uv run --project .. python ../scripts/solver_kolo.py jobs > solverkolo_jobs.txt
    PYTHONPATH=../scripts uv run --project .. python ../scripts/solver_kolo.py run --stage 1 --form standing --hands 2 --variant B --texts manuscript --job solverkolo_B_standing_h2_manuscript_s1
    PYTHONPATH=../scripts uv run --project .. python ../scripts/solver_kolo.py summary --variant B > solver_kolo_B_run.txt
"""

from __future__ import annotations

import re
import sys
import csv
import json
import math
import time
import argparse
import functools
from pathlib import Path
from dataclasses import dataclass, field

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import canon_alphabet as canon  # noqa: E402
from f57v_reading import joined  # noqa: E402

RINGS_TABLE = Path("f57v_prstence.tsv")
POSITIONS = 68
PLACES = 17
CLICK = 360 / POSITIONS
WRITTEN = frozenset(("o", "l", "d", "r", "k", "m", "f", "p", "t", "y", "e"))
TWELVE = 11
WHEELS = 19
ITERATIONS = 25
TOLERANCE = 1e-5
TOP = 3
PARTS = 4
SCREEN_INNER = 0.15
CHUNK_BYTES = 120_000_000
DIRICHLET = 0.1
EPS_FLOOR = 1e-3
SEED = 2110
PLANT_K = 1
PLANT_TURN = 23
PLANT_START = 20
START_SHARE = 0.85
SLIP = 0.05
OMIT = 0.03
COPY = 0.04
GENERATED = 5
VARIANTS = {
    "A": dict(emission="free", heads=("F", "S"), back=None, inner=False),
    "B": dict(emission="wheel", heads=("F", "S"), back=None, inner=True),
    "Bs": dict(emission="wheel", heads=("F", "L", "S"), back="next", inner=True),
    "Bo": dict(emission="wheel", heads=("F", "L", "S"), back="own", inner=True),
}
CHECKPOINTS = Path("checkpoints")
STATUS_DIR = Path("lamac_status")
# The work of the status in EM passes of one walking config; rpi5 21 Oct 2026, written h2: a walking config 0.34 s
# a pass, a free one 0.1 s, one k of the sieve (forward over 68 turns) 8.6 s.
FREE_PASS = 0.3
SIEVE_PASS = 25.0

PREDICTION = """\
Prediction (written before any number, 21 Oct 2026):
  control: at F = 0.5 stage 1 puts the planted k first, stage 2 the planted turn (within a click) and the start of the
    first word within a click of the planted one; the real wheel's best gain is above all 19 shuffled wheels and above
    every draw of nulls (b) and (c) of the plant. At F = 0.3 the same for k and the wheels, the turn may miss.
  manuscript: if lines walk the wheel as stated, the real wheel stands above the 19 shuffled ones and above (b) and (c)
    in hands 2 and 3 on most forms; if the seam alone carries the order, it stands above (a) but not above (b)."""

Key = tuple[tuple[str, ...], ...]


@dataclass
class Wheel:
    """The row (68 positions: the sign the book writes there, or None) and rings 1, 3, 4 as (text, start, end)."""

    row: list[str | None]
    mids: list[float]
    rings: dict[int, list[tuple[str, float, float]]]

    def shuffled(self, rng: np.random.Generator) -> Wheel:
        """One permutation of the 17 places for every quarter, the texts of rings 1, 3, 4 dealt among their arcs."""
        order = rng.permutation(PLACES)
        row = [self.row[q * PLACES + order[p]] for q in range(4) for p in range(PLACES)]
        rings = {}
        for ring, items in self.rings.items():
            texts = [items[i][0] for i in rng.permutation(len(items))]
            rings[ring] = [(t, s, e) for t, (_, s, e) in zip(texts, items)]
        return Wheel(row, self.mids, rings)

    def on_ray(self, ring: int, angle: float) -> str | None:
        for text, start, end in self.rings[ring]:
            if (angle - start) % 360 <= (end - start) % 360:
                return text
        return None


def load_wheel(r_twelve: bool = False, merge_pf: bool = False) -> Wheel:
    with RINGS_TABLE.open() as table:
        rows = list(csv.DictReader(table, delimiter="\t"))
    raw = {f"prstenec{ring}": [(row["text"], float(row["uhel_zacatku"]), float(row["uhel_konce"])) for row in rows if row["prstenec"] == str(ring)] for ring in (1, 2, 3, 4)}
    items = joined(raw)
    row_items = items["prstenec2"]
    if len(row_items) != POSITIONS:
        raise ValueError(f"ring 2 has {len(row_items)} items, not {POSITIONS}")
    row = []
    for s, (text, _, _) in enumerate(row_items):
        sign = "p" if merge_pf and text == "f" else text
        written = sign in WRITTEN and (s % PLACES != TWELVE or r_twelve)
        row.append(sign if written else None)
    mids = [(start + (end - start) % 360 / 2) % 360 for _, start, end in row_items]
    return Wheel(row, mids, {ring: items[f"prstenec{ring}"] for ring in (1, 3, 4)})


CUT = {"frame": True}
EMPTY = "\u2205"
EMPTY_KEY: tuple = ((EMPTY,),)


def set_unit(unit: str) -> None:
    """word: the first and last unit of the word; frame: of its front and back frame (lamac_ramstav's cut)."""
    CUT["frame"] = unit == "frame"
    frames.cache_clear()


@functools.lru_cache(maxsize=None)
def frames(text: str, merge_pf: bool = False) -> tuple[tuple, tuple]:
    """
    (front units, back units) of a written word or item, each unit its readings. word: the first and the last unit.
    frame: the cut of lamac_ramstav (its default Reading: the core from the first to the last gallows or bench with
    the runs of e beside it, a word without one has its first run of e as the core, without that it is all front).
    """
    units = tuple(canon.unit_readings(text, merge_pf=merge_pf))
    if not CUT["frame"]:
        return units[:1], units[-1:]
    import lamac_ramstav as ram

    reading = ram.Reading()
    span = ram.core_span([ram.unit_kind(u) for u in units], reading.core, reading.sh_core, reading.no_high)
    if span is None:
        return units, ()
    return units[: span[0]], units[span[1]:]


def first_key(text: str, merge_pf: bool = False) -> Key:
    front = frames(text, merge_pf)[0]
    return front[0] if front else EMPTY_KEY


def last_key(text: str, merge_pf: bool = False) -> Key:
    back = frames(text, merge_pf)[1]
    return back[-1] if back else EMPTY_KEY


def front_signs(text: str, merge_pf: bool = False) -> frozenset[str]:
    """The wheel signs the front of a written word or item can show (first glyph of every reading; EMPTY)."""
    return frozenset(r[0] for r in first_key(text, merge_pf))


def back_signs(text: str, merge_pf: bool = False) -> frozenset[str]:
    return frozenset(r[-1] for r in last_key(text, merge_pf))


def channel_sets(wheel: Wheel, channel: str, head: str, turn: int, states: int, merge_pf: bool = False) -> list[frozenset[str]]:
    """For every state the signs the channel shows to the head (F, S: fronts; L: backs)."""
    signs = back_signs if head == "L" else front_signs
    if channel == "row":
        if states == PLACES:
            return [frozenset(wheel.row[q * PLACES + p] for q in range(4)) - {None} for p in range(PLACES)]
        return [frozenset({wheel.row[s]}) if wheel.row[s] else frozenset() for s in range(POSITIONS)]
    ring = int(channel[-1])
    shift = turn * CLICK if ring in (3, 4) else 0.0
    out = []
    for s in range(states):
        text = wheel.on_ray(ring, (wheel.mids[s] - shift) % 360)
        out.append(signs(text, merge_pf) if text else frozenset())
    return out


@dataclass
class Word:
    first: Key
    last: Key
    written: str


@dataclass
class Piece:
    page: str
    words: list[Word]
    letter: Key | None


def manuscript(form: str, hands: str, q_strip: bool = False, merge_pf: bool = False) -> list[Piece]:
    """The pieces of writing of the text of paragraphs of the hands in one form of corpus.py."""
    import corpus
    import metrics

    layers = metrics.STACKS[form]
    pieces: list[Piece] = []
    for paragraph in corpus.paragraph_tokens(hands=hands):
        for line in paragraph:
            parts: dict[int, list] = {}
            for token in line:
                parts.setdefault(token.part, []).append(token)
            for number in sorted(parts):
                words = []
                for token in parts[number]:
                    for glyphs in corpus.words_of(token, layers):
                        text = "".join(glyphs)
                        if q_strip and text.startswith("q") and len(text) > 1:
                            text = text[1:]
                        if text:
                            words.append(Word(first_key(text, merge_pf), last_key(text, merge_pf), text))
                first = parts[number][0]
                letter = None
                if number == min(parts) and "letters" in layers and first.letter != "-":
                    letter = canon.unit_readings(first.letter.split(":")[-1], merge_pf=merge_pf)[0]
                if words:
                    pieces.append(Piece(first.page, words, letter))
    return pieces


@dataclass
class Encoded:
    """Observations per head, (pieces, positions), the index of the head's categories or missing (= len)."""

    obs: dict[str, np.ndarray]
    valid: np.ndarray
    cats: dict[str, list[Key]]
    lengths: np.ndarray
    words: int


def encode(pieces: list[Piece], heads: tuple[str, ...], back: str | None, cats: dict[str, list[Key]] | None = None) -> Encoded:
    n = len(pieces)
    longest = max(len(p.words) for p in pieces)
    width = longest + 2
    if cats is None:
        cats = {}
        for head in heads:
            seen: dict[Key, int] = {}
            for piece in pieces:
                for key in head_keys(piece, head):
                    seen[key] = seen.get(key, 0) + 1
            cats[head] = sorted(seen, key=lambda k: (-seen[k], k))
    index = {head: {key: i for i, key in enumerate(cats[head])} for head in heads}
    obs = {}
    for head in heads:
        missing = len(cats[head])
        grid = np.full((n, width), missing, dtype=np.int32)
        for i, piece in enumerate(pieces):
            for t, key in head_positions(piece, head, back):
                grid[i, t] = index[head].get(key, missing)
        obs[head] = grid
    lengths = np.array([len(p.words) for p in pieces])
    last = lengths + (1 if back == "next" else 0)
    valid = np.arange(width - 1)[None, :] < last[:, None]
    return Encoded(obs, valid, cats, lengths, int(lengths.sum()))


def head_keys(piece: Piece, head: str) -> list[Key]:
    if head == "F":
        return [w.first for w in piece.words]
    if head == "L":
        return [w.last for w in piece.words]
    return [piece.letter] if piece.letter else []


def head_positions(piece: Piece, head: str, back: str | None) -> list[tuple[int, Key]]:
    if head == "F":
        return [(j + 1, w.first) for j, w in enumerate(piece.words)]
    if head == "L":
        offset = 2 if back == "next" else 1
        return [(j + offset, w.last) for j, w in enumerate(piece.words)]
    return [(0, piece.letter)] if piece.letter else []


@dataclass
class Spec:
    states: int
    emission: str
    heads: tuple[str, ...]
    channels: dict[str, tuple[str, ...]]
    iterations: int = ITERATIONS


@dataclass
class Config:
    k: int | None
    turn: int | None = None


@dataclass
class Params:
    """Parameters of a set of configs, leading axis = config."""

    w: np.ndarray
    shifts: np.ndarray
    eps: np.ndarray
    pi: np.ndarray
    pi0: np.ndarray
    free: np.ndarray
    E: dict[str, np.ndarray] = field(default_factory=dict)
    lam: dict[str, np.ndarray] = field(default_factory=dict)
    b: dict[str, np.ndarray] = field(default_factory=dict)
    m: dict[str, np.ndarray] = field(default_factory=dict)
    W: dict[str, np.ndarray] = field(default_factory=dict)
    signs: dict[str, list[str]] = field(default_factory=dict)

    def take(self, sel) -> Params:
        pick = lambda d: {h: v[sel] for h, v in d.items()}  # noqa: E731
        return Params(self.w[sel], self.shifts[sel], self.eps[sel], self.pi[sel], self.pi0[sel], self.free[sel], pick(self.E), pick(self.lam), pick(self.b), pick(self.m), pick(self.W), self.signs)


def support(cats: list[Key], signs: list[str], head: str) -> np.ndarray:
    """(signs, categories): may sign x be shown by a unit of the category (the canon's readings)."""
    out = np.zeros((len(signs), len(cats)))
    for o, key in enumerate(cats):
        shown = {r[-1] for r in key} if head == "L" else {r[0] for r in key}
        for x, sign in enumerate(signs):
            out[x, o] = sign in shown
    return out


def channel_matrix(sets: list[frozenset[str]], signs: list[str]) -> np.ndarray:
    """(states, signs): 1 / |set| for the signs of the state's set that a unit can show."""
    index = {s: i for i, s in enumerate(signs)}
    out = np.zeros((len(sets), len(signs)))
    for s, found in enumerate(sets):
        kept = [index[x] for x in found if x in index]
        for x in kept:
            out[s, x] = 1 / len(kept)
    return out


def initial(enc: Encoded, spec: Spec, configs: list[Config], wheel: Wheel | None, rng: np.random.Generator, merge_pf: bool = False) -> Params:
    c, S = len(configs), spec.states
    shifts = np.zeros((c, 4), dtype=np.int64)
    w = np.zeros((c, 4))
    eps = np.ones(c)
    free = np.array([cf.k is None for cf in configs])
    for i, cf in enumerate(configs):
        if cf.k is None:
            continue
        shifts[i] = [cf.k % S, (cf.k - 1) % S, (cf.k + 1) % S, (2 * cf.k) % S]
        w[i] = [0.6, 0.05, 0.05, 0.05]
        eps[i] = 0.25
    params = Params(w, shifts, eps, np.full((c, S), 1 / S), np.full((c, S), 1 / S), free)
    for head in spec.heads:
        counts = np.bincount(enc.obs[head].ravel(), minlength=len(enc.cats[head]) + 1)[:-1] + 1.0
        empirical = counts / counts.sum()
        if spec.emission == "free":
            noise = rng.dirichlet(np.full(len(empirical), 5.0), size=(c, S))
            E = empirical[None, None, :] * noise
            params.E[head] = E / E.sum(2, keepdims=True)
            continue
        signs = head_signs(wheel, spec, head, merge_pf)
        supp = support(enc.cats[head], signs, head)
        shown = supp.sum(1) > 0
        signs = [x for x, ok in zip(signs, shown) if ok]
        supp = supp[shown]
        channels = spec.channels[head]
        W = np.zeros((c, len(channels), S, len(signs)))
        cache: dict = {}
        for i, cf in enumerate(configs):
            for j, channel in enumerate(channels):
                turn = cf.turn or 0
                key = (channel, turn)
                if key not in cache:
                    cache[key] = channel_matrix(channel_sets(wheel, channel, head, turn, S, merge_pf), signs)
                W[i, j] = cache[key]
        m = supp * empirical[None, :]
        m = m / np.maximum(m.sum(1, keepdims=True), 1e-300)
        params.W[head] = W
        params.signs[head] = signs
        params.m[head] = np.broadcast_to(m, (c, *m.shape)).copy()
        params.b[head] = np.broadcast_to(empirical, (c, len(empirical))).copy()
        lam = np.full((c, 1 + len(channels)), 0.5 / max(len(channels), 1))
        lam[:, 0] = 0.5
        params.lam[head] = lam
    return params


def head_signs(wheel: Wheel, spec: Spec, head: str, merge_pf: bool = False) -> list[str]:
    """Every sign a channel of the head can show on the real wheel (a shuffled wheel has the same signs)."""
    found: set[str] = set()
    signs = back_signs if head == "L" else front_signs
    for channel in spec.channels[head]:
        if channel == "row":
            found |= {x for x in wheel.row if x}
            continue
        for text, _, _ in wheel.rings[int(channel[-1])]:
            found |= signs(text, merge_pf)
    return sorted(found)


def emissions(params: Params, spec: Spec) -> dict[str, np.ndarray]:
    """(configs, states, categories) per head."""
    if spec.emission == "free":
        return params.E
    out = {}
    for head in spec.heads:
        W, m, b, lam = params.W[head], params.m[head], params.b[head], params.lam[head]
        A = W.sum(3) > 0
        M = np.einsum("cksx,cxo->ckso", W, m)
        shown = A[..., None] * M + (~A)[..., None] * b[:, None, None, :]
        out[head] = lam[:, 0, None, None] * b[:, None, :] + np.einsum("ck,ckso->cso", lam[:, 1:], shown)
    return out


def chunks(enc: Encoded, spec: Spec, free: np.ndarray) -> list[slice]:
    """Slices of configs that fit CHUNK_BYTES, each within one run of free or of walking configs."""
    per = enc.obs[spec.heads[0]].size * spec.states * 8
    size = max(1, CHUNK_BYTES // max(per, 1))
    out = []
    start = 0
    while start < len(free):
        end = start
        while end < len(free) and free[end] == free[start] and end - start < size:
            end += 1
        out.append(slice(start, end))
        start = end
    return out


def steps(P: Params, S: int) -> np.ndarray:
    """(configs, S): the weight of every step d of the four steps (the jump apart); duplicates add up."""
    C = len(P.eps)
    out = np.zeros((C, S))
    for j in range(4):
        np.add.at(out, (np.arange(C), P.shifts[:, j] % S), P.w[:, j])
    return out


def forward_backward(enc: Encoded, spec: Spec, P: Params, E: dict[str, np.ndarray]) -> dict:
    """
    One E-step for a chunk of configs: log likelihood per config and piece, expected counts. The transition is a
    circular convolution with the steps plus the jump, so forward, backward and the counts of every step go through
    the FFT along the states, all configs at once. Past the end of a piece the observations are missing and the
    kernel is stochastic, so the chain runs on with scale 1 and the likelihood is untouched; only the counts of
    transitions are masked there.
    """
    C, S = len(P.eps), spec.states
    N, T = enc.obs[spec.heads[0]].shape
    rows = {h: np.concatenate([E[h], np.ones((C, S, 1))], axis=2).transpose(0, 2, 1).copy() for h in spec.heads}
    F_steps = np.fft.rfft(steps(P, S), axis=1)[:, None, :]
    eps_pi = (P.eps[:, None] * P.pi)[:, None, :]

    def emit(t: int) -> np.ndarray:
        out = None
        for h in spec.heads:
            col = enc.obs[h][:, t]
            if (col < len(enc.cats[h])).any():
                part = rows[h][:, col, :]
                out = part if out is None else out * part
        return np.ones((C, N, S)) if out is None else out

    if P.free.all():
        return free_counts(enc, spec, P, emit)
    alpha = np.empty((T, C, N, S))
    scale = np.ones((T, C, N))
    a = P.pi0[:, None, :] * emit(0)
    c = a.sum(2)
    alpha[0] = a / c[..., None]
    scale[0] = c
    for t in range(T - 1):
        pred = np.maximum(np.fft.irfft(np.fft.rfft(alpha[t], axis=2) * F_steps, n=S, axis=2), 0.0) + eps_pi
        new = pred * emit(t + 1)
        c = new.sum(2)
        alpha[t + 1] = new / c[..., None]
        scale[t + 1] = c
    loglik = np.log(scale).sum(0)
    corr = np.zeros((C, S // 2 + 1), dtype=complex)
    jump = np.zeros((C, S))
    beta = np.ones((C, N, S))
    for t in range(T - 2, -1, -1):
        eb = emit(t + 1) * beta / scale[t + 1][..., None]
        F_eb = np.fft.rfft(eb, axis=2)
        v = enc.valid[:, t]
        if v.any():
            corr += (np.conj(np.fft.rfft(alpha[t][:, v, :], axis=2)) * F_eb[:, v, :]).sum(1)
            jump += eb[:, v, :].sum(1)
        back = np.maximum(np.fft.irfft(F_eb * np.conj(F_steps), n=S, axis=2), 0.0)
        beta = back + (eps_pi * eb).sum(2, keepdims=True)
        alpha[t] *= beta
    lagged = np.fft.irfft(corr, n=S, axis=1)
    xi = P.w * np.take_along_axis(lagged, P.shifts % S, axis=1)
    jump = P.eps[:, None] * P.pi * jump
    return {"loglik": loglik, "xi": xi, "jump": jump, "gamma0": alpha[0].sum(1), "G": posterior_counts(enc, spec, alpha)}


def posterior_counts(enc: Encoded, spec: Spec, gamma: np.ndarray) -> dict[str, np.ndarray]:
    """(configs, states, categories) per head: the posterior of every state summed over the observations of a category."""
    _, C, _, S = gamma.shape
    G = {}
    for h in spec.heads:
        O = len(enc.cats[h])
        n_idx, t_idx = np.nonzero(enc.obs[h] < O)
        cats = enc.obs[h][n_idx, t_idx]
        g = np.zeros((C, S, O))
        if len(cats):
            order = np.argsort(cats, kind="stable")
            sorted_cats = cats[order]
            posterior = gamma[t_idx[order], :, n_idx[order], :]
            starts = np.r_[0, np.nonzero(np.diff(sorted_cats))[0] + 1]
            g[:, :, sorted_cats[starts]] = np.add.reduceat(posterior, starts, axis=0).transpose(1, 2, 0)
        G[h] = g
    return G


def emitter(enc: Encoded, spec: Spec, E: dict[str, np.ndarray]):
    """emit(t) -> (configs, pieces, states): the product of the heads' emissions at position t, 1 where missing."""
    C, S = next(iter(E.values())).shape[:2]
    N = enc.obs[spec.heads[0]].shape[0]
    rows = {h: np.concatenate([E[h], np.ones((C, S, 1))], axis=2).transpose(0, 2, 1).copy() for h in spec.heads}

    def emit(t: int) -> np.ndarray:
        out = None
        for h in spec.heads:
            col = enc.obs[h][:, t]
            if (col < len(enc.cats[h])).any():
                part = rows[h][:, col, :]
                out = part if out is None else out * part
        return np.ones((C, N, S)) if out is None else out

    return emit


def forward_loglik(enc: Encoded, spec: Spec, P: Params, E: dict[str, np.ndarray]) -> np.ndarray:
    """The log likelihood of every config, forward only (nothing stored, nothing counted)."""
    S = spec.states
    T = enc.obs[spec.heads[0]].shape[1]
    emit = emitter(enc, spec, E)
    F_steps = np.fft.rfft(steps(P, S), axis=1)[:, None, :]
    eps_pi = (P.eps[:, None] * P.pi)[:, None, :]
    a = P.pi0[:, None, :] * emit(0)
    c = a.sum(2)
    a /= c[..., None]
    total = np.log(c).sum(1)
    for t in range(T - 1):
        a = (np.maximum(np.fft.irfft(np.fft.rfft(a, axis=2) * F_steps, n=S, axis=2), 0.0) + eps_pi) * emit(t + 1)
        c = a.sum(2)
        a /= c[..., None]
        total += np.log(c).sum(1)
    return total


def screen(enc: Encoded, variant: str, wheel: Wheel, params1: Params, ks: list[int], merge_pf: bool = False, progress: Progress | None = None) -> tuple[np.ndarray, np.ndarray]:
    """
    The sieve between the stages: for every k of stage 1 and every turn r, the likelihood of the stage 1 fit of k
    with the inner rings added at turn r with the fixed weight SCREEN_INNER each (taken from the other channels and the
    background in proportion), forward only, no EM. Returns per k the best log likelihood over r and that r. Stage 1
    alone is blind to what the inner wheel writes; the sieve lets stage 2 refit the k that are best with some turn.
    """
    spec = spec_of(variant, POSITIONS, 2)
    configs = [Config(0, r) for r in range(POSITIONS)]
    base = initial(enc, spec, configs, wheel, np.random.default_rng(0), merge_pf)
    best = np.full(len(ks), -np.inf)
    turn = np.zeros(len(ks), dtype=int)
    rows = np.arange(POSITIONS)
    for i, k in enumerate(ks):
        c = i + 1
        base.shifts[:] = [k % POSITIONS, (k - 1) % POSITIONS, (k + 1) % POSITIONS, (2 * k) % POSITIONS]
        for name in ("w", "eps", "pi", "pi0"):
            getattr(base, name)[:] = getattr(params1, name)[c]
        for h in spec.heads:
            base.b[h][:] = params1.b[h][c]
            inner = len(spec.channels[h]) - (len(params1.lam[h][c]) - 1)
            lam = np.concatenate([params1.lam[h][c] * (1 - inner * SCREEN_INNER), np.full(inner, SCREEN_INNER)])
            base.lam[h][:] = lam
            old = {x: j for j, x in enumerate(params1.signs[h])}
            for j, x in enumerate(base.signs[h]):
                if x in old:
                    base.m[h][:, j] = params1.m[h][c, old[x]]
        E = emissions(base, spec)
        ll = forward_loglik(enc, spec, base, E)
        best[i], turn[i] = ll.max(), int(rows[np.argmax(ll)])
        if progress is not None:
            progress.advance(SIEVE_PASS, i + 1, len(ks), f"sieve over every turn, k {k}")
    return best, turn


def free_counts(enc: Encoded, spec: Spec, P: Params, emit) -> dict:
    """
    The E-step of free configs (every word a jump, eps = 1, no steps): the positions are independent, the posterior
    of a position is pi (pi0 at position 0) times its emission, normalized; the same numbers as forward_backward
    gives them, without the convolutions.
    """
    C, S = len(P.eps), spec.states
    N, T = enc.obs[spec.heads[0]].shape
    gamma = np.empty((T, C, N, S))
    scale = np.ones((T, C, N))
    jump = np.zeros((C, S))
    for t in range(T):
        a = (P.pi0 if t == 0 else P.pi)[:, None, :] * emit(t)
        c = a.sum(2)
        gamma[t] = a / c[..., None]
        scale[t] = c
        if t:
            v = enc.valid[:, t - 1]
            jump += gamma[t][:, v, :].sum(1)
    return {"loglik": np.log(scale).sum(0), "xi": np.zeros((C, 4)), "jump": jump, "gamma0": gamma[0].sum(1), "G": posterior_counts(enc, spec, gamma)}


def m_step(P: Params, spec: Spec, stats: dict, E: dict[str, np.ndarray]) -> None:
    moving = ~P.free
    total = stats["xi"].sum(1) + stats["jump"].sum(1)
    if moving.any():
        w = (stats["xi"] + DIRICHLET) / (total + 5 * DIRICHLET)[:, None]
        eps = (stats["jump"].sum(1) + DIRICHLET) / (total + 5 * DIRICHLET)
        eps = np.maximum(eps, EPS_FLOOR)
        norm = w.sum(1) + eps
        P.w[moving] = (w / norm[:, None])[moving]
        P.eps[moving] = (eps / norm)[moving]
    P.pi[:] = (stats["jump"] + DIRICHLET) / (stats["jump"] + DIRICHLET).sum(1, keepdims=True)
    P.pi0[:] = (stats["gamma0"] + DIRICHLET) / (stats["gamma0"] + DIRICHLET).sum(1, keepdims=True)
    for h in spec.heads:
        G = stats["G"][h]
        if spec.emission == "free":
            new = G + DIRICHLET
            P.E[h][:] = new / new.sum(2, keepdims=True)
            continue
        W, m, b, lam = P.W[h], P.m[h], P.b[h], P.lam[h]
        R = G / np.maximum(E[h], 1e-300)
        A = W.sum(3) > 0
        M = np.einsum("cksx,cxo->ckso", W, m)
        lam0 = lam[:, 0] * (b * R.sum(1)).sum(1)
        shown = A[..., None] * M + (~A)[..., None] * b[:, None, None, :]
        lam_c = lam[:, 1:] * np.einsum("ckso,cso->ck", shown, R)
        nb = lam[:, 0, None] * b * R.sum(1) + b * np.einsum("ck,cks,cso->co", lam[:, 1:], (~A).astype(float), R)
        Q = np.einsum("ck,cksx,cso->cxo", lam[:, 1:], W, R)
        nm = m * Q
        new_lam = np.concatenate([lam0[:, None], lam_c], axis=1) + DIRICHLET
        P.lam[h][:] = new_lam / new_lam.sum(1, keepdims=True)
        P.b[h][:] = (nb + DIRICHLET) / (nb + DIRICHLET).sum(1, keepdims=True)
        supp = m > 0
        nm = np.where(supp, nm + DIRICHLET * 0.1, 0.0)
        P.m[h][:] = nm / np.maximum(nm.sum(2, keepdims=True), 1e-300)


def fit(enc: Encoded, spec: Spec, configs: list[Config], wheel: Wheel | None, rng: np.random.Generator, merge_pf: bool = False, warm: tuple[Params, list[int]] | None = None, progress: Progress | None = None) -> tuple[np.ndarray, np.ndarray, Params]:
    """
    EM for every config: (bits per word per config, log likelihood per config and piece, fitted params). warm =
    (params of an earlier fit, for every config the index there to start from): the walk (steps, jump, pi, pi0) and
    the background of every head the configs share are taken over, the rest starts afresh. progress counts the
    passes of fit_work: every pass, a chunk that converges early its skipped passes at once.
    """
    params = initial(enc, spec, configs, wheel, rng, merge_pf)
    if warm is not None:
        old, source = warm
        for name in ("w", "eps", "pi", "pi0"):
            getattr(params, name)[:] = getattr(old, name)[source]
        for h in params.b:
            if h in old.b:
                params.b[h][:] = old.b[h][source]
    N = len(enc.lengths)
    final = np.zeros(len(configs))
    pieces = np.zeros((len(configs), N))
    parts = chunks(enc, spec, params.free)
    passes = spec.iterations + 1
    for c, part in enumerate(parts):
        P = params.take(part)
        work = pass_work(P.free)
        previous = None
        for i in range(spec.iterations):
            E = emissions(P, spec)
            stats = forward_backward(enc, spec, P, E)
            ll = stats["loglik"].sum(1)
            m_step(P, spec, stats, E)
            if previous is not None and np.all(np.abs(ll - previous) / enc.words / math.log(2) < TOLERANCE):
                if progress is not None:
                    progress.advance(work * (spec.iterations - i), c + 1, len(parts), f"EM converged at pass {i + 1}/{passes}")
                break
            previous = ll
            if progress is not None:
                progress.advance(work, c + 1, len(parts), f"EM pass {i + 1}/{passes}")
        E = emissions(P, spec)
        stats = forward_backward(enc, spec, P, E)
        final[part] = stats["loglik"].sum(1)
        pieces[part] = stats["loglik"]
        put_back(params, P, part)
        if progress is not None:
            progress.advance(work, c + 1, len(parts), f"EM pass {passes}/{passes}")
    return -final / enc.words / math.log(2), pieces, params


def fit_work(enc: Encoded, spec: Spec, configs: list[Config]) -> float:
    """The passes fit makes at most (every chunk its iterations and the final E-step), in walking configs."""
    free = np.array([cf.k is None for cf in configs])
    return sum(pass_work(free[part]) * (spec.iterations + 1) for part in chunks(enc, spec, free))


def pass_work(free: np.ndarray) -> float:
    return float(np.where(free, FREE_PASS, 1.0).sum())


def put_back(params: Params, P: Params, part: slice) -> None:
    for name in ("w", "shifts", "eps", "pi", "pi0"):
        getattr(params, name)[part] = getattr(P, name)
    for d, src in ((params.E, P.E), (params.lam, P.lam), (params.b, P.b), (params.m, P.m), (params.W, P.W)):
        for h in src:
            d[h][part] = src[h]


def spec_of(variant: str, states: int, stage: int) -> Spec:
    v = VARIANTS[variant]
    if v["emission"] == "free":
        return Spec(states, "free", v["heads"], {})
    outer = ("row",) if states == PLACES else ("row", "ring1")
    inner = ("ring3", "ring4") if stage == 2 and states == POSITIONS else ()
    channels = {h: (("row",) if h == "S" else outer + inner) for h in v["heads"]}
    return Spec(states, "wheel", v["heads"], channels)


def stage_one(pieces: list[Piece], variant: str, wheel: Wheel | None, states: int = POSITIONS, top: int = TOP, ks: list[int] | None = None, seed: int = SEED, merge_pf: bool = False, iterations: int = ITERATIONS, progress: Progress | None = None) -> dict:
    """Stage 1 over every k: the gains, the best k, the start, the fit, and what stage 2 starts from (warm)."""
    v = VARIANTS[variant]
    spec = spec_of(variant, states, 1)
    spec.iterations = iterations
    enc = encode(pieces, spec.heads, v["back"])
    ks = list(range(states)) if ks is None else ks
    configs = [Config(None)] + [Config(k) for k in ks]
    sieving = VARIANTS[variant]["inner"] and states == POSITIONS and wheel is not None
    if progress is not None:
        progress.expect(fit_work(enc, spec, configs) + (SIEVE_PASS * len(ks) if sieving else 0.0))
    bits, _, params = fit(enc, spec, configs, wheel, np.random.default_rng(seed), merge_pf, progress=progress)
    gains = bits[0] - bits[1:]
    best = int(np.argmax(gains))
    if sieving:
        sieve, sieve_turn = screen(enc, variant, wheel, params, ks, merge_pf, progress)
        chosen = [ks[i] for i in np.argsort(-sieve)[:top]]
    else:
        sieve, sieve_turn = None, None
        chosen = [ks[i] for i in np.argsort(-gains)[:top]]
    keep = [0] + [1 + ks.index(k) for k in chosen]
    warm = {"ks": chosen, "w": params.w[keep].tolist(), "eps": params.eps[keep].tolist(), "pi": params.pi[keep].tolist(), "pi0": params.pi0[keep].tolist(), "b": {h: params.b[h][keep].tolist() for h in params.b}}
    if sieve is not None:
        warm["sieve"] = [float(sieve[ks.index(k)]) for k in chosen]
    out = {"words": enc.words, "pieces": len(pieces), "free_bits": float(bits[0]), "gains": [round(float(g), 5) for g in gains], "ks": ks, "best_k": ks[best], "stage1": float(gains[best]), "stage2": None}
    out["start"] = first_word_start(params, best + 1, states)
    out["fit"] = (spec, enc, params.take(slice(best + 1, best + 2)))
    out["warm"] = warm
    if sieve is not None:
        out["sieve_ks"] = chosen
        out["sieve_turns"] = [int(sieve_turn[ks.index(k)]) for k in chosen]
    return out


def warm_params(warm: dict) -> Params:
    """The walk and the backgrounds stage 1 left for the free config and the chosen k (see stage_one)."""
    n = len(warm["eps"])
    P = Params(np.array(warm["w"]), np.zeros((n, 4), dtype=np.int64), np.array(warm["eps"]), np.array(warm["pi"]), np.array(warm["pi0"]), np.zeros(n, dtype=bool))
    P.b = {h: np.array(x) for h, x in warm["b"].items()}
    return P


def stage_two(pieces: list[Piece], variant: str, wheel: Wheel, warm: dict, ranks: list[int], seed: int = SEED, merge_pf: bool = False, iterations: int = ITERATIONS, progress: Progress | None = None) -> dict:
    """
    Stage 2 for the k of stage 1 at the given ranks: every turn r with ring3 and ring4 added, each r against its
    own free model; the best (k, turn), its start, the turn gains and the page turn, and the fit.
    """
    v = VARIANTS[variant]
    spec = spec_of(variant, POSITIONS, 2)
    spec.iterations = max(8, iterations // 2)
    enc = encode(pieces, spec.heads, v["back"])
    chosen = [warm["ks"][i] for i in ranks]
    configs = [Config(None, r) for r in range(POSITIONS)] + [Config(k, r) for k in chosen for r in range(POSITIONS)]
    source = [0] * POSITIONS + [1 + i for i in ranks for _ in range(POSITIONS)]
    if progress is not None:
        progress.expect(fit_work(enc, spec, configs))
    bits, piece_ll, params = fit(enc, spec, configs, wheel, np.random.default_rng(seed), merge_pf, warm=(warm_params(warm), source), progress=progress)
    free = bits[:POSITIONS]
    table = np.array([[free[r] - bits[POSITIONS + i * POSITIONS + r] for r in range(POSITIONS)] for i in range(len(chosen))])
    i, r = np.unravel_index(np.argmax(table), table.shape)
    c = POSITIONS + i * POSITIONS + int(r)
    return {"stage2": float(table[i, r]), "best_k2": chosen[i], "best_turn": int(r), "turn_gains": [round(float(x), 5) for x in table[i]], "start2": first_word_start(params, c, POSITIONS), "pageturn": page_turn_gain(pieces, piece_ll, len(chosen), enc.words), "fit": (spec, enc, params.take(slice(c, c + 1)))}


def solve(pieces: list[Piece], variant: str, wheel: Wheel | None, states: int = POSITIONS, top: int = TOP, ks: list[int] | None = None, seed: int = SEED, merge_pf: bool = False, iterations: int = ITERATIONS, inner: bool = True) -> dict:
    """Stage 1 over k, stage 2 over the best k x every turn (B variants); the family's best gains and the fit."""
    out = stage_one(pieces, variant, wheel, states, top, ks, seed, merge_pf, iterations)
    if inner and VARIANTS[variant]["inner"] and states == POSITIONS and wheel is not None:
        out.update(stage_two(pieces, variant, wheel, out["warm"], list(range(len(out["warm"]["ks"]))), seed, merge_pf, iterations))
    return out


def first_word_start(params: Params, c: int, states: int) -> int:
    """The most probable state of the first word (pi0 one step on)."""
    p0 = params.pi0[c]
    first = params.eps[c] * params.pi[c]
    for j in range(4):
        first = first + params.w[c, j] * np.roll(p0, int(params.shifts[c, j]))
    return int(np.argmax(first))


def page_turn_gain(pieces: list[Piece], piece_ll: np.ndarray, chosen: int, words: int) -> float:
    """Every page its own turn: the likelihood of a page mixed over the 68 turns, k against its free model."""
    pages: dict[str, list[int]] = {}
    for i, p in enumerate(pieces):
        pages.setdefault(p.page, []).append(i)
    groups = list(pages.values())

    def mixed(rows: np.ndarray) -> float:
        total = 0.0
        for g in groups:
            per_turn = rows[:, g].sum(1)
            top = per_turn.max()
            total += top + math.log(np.exp(per_turn - top).sum() / len(per_turn))
        return total

    free = mixed(piece_ll[:POSITIONS])
    best = max(mixed(piece_ll[POSITIONS + i * POSITIONS: POSITIONS + (i + 1) * POSITIONS]) for i in range(chosen))
    return float((best - free) / words / math.log(2))


def shuffle_in_pieces(pieces: list[Piece], rng: np.random.Generator) -> list[Piece]:
    return [Piece(p.page, [p.words[i] for i in rng.permutation(len(p.words))], p.letter) for p in pieces]


def deal(pieces: list[Piece], rng: np.random.Generator, key) -> list[Piece]:
    """Words dealt among the places of the page with the same key(piece, j)."""
    out = [Piece(p.page, list(p.words), p.letter) for p in pieces]
    by_page: dict[str, list[int]] = {}
    for i, p in enumerate(pieces):
        by_page.setdefault(p.page, []).append(i)
    for rows in by_page.values():
        pools: dict = {}
        for i in rows:
            for j in range(len(pieces[i].words)):
                pools.setdefault(key(pieces[i], j), []).append((i, j))
        for places in pools.values():
            words = [pieces[i].words[j] for i, j in places]
            for (i, j), k in zip(places, rng.permutation(len(places))):
                out[i].words[j] = words[k]
    return out


def seam_null(pieces: list[Piece], rng: np.random.Generator) -> list[Piece]:
    """Holds the sequence of last units and the table last -> next first: places keyed by (last before, own last)."""
    return deal(pieces, rng, lambda p, j: (p.words[j - 1].last if j else None, p.words[j].last))


def place_null(pieces: list[Piece], rng: np.random.Generator) -> list[Piece]:
    return deal(pieces, rng, lambda p, j: j)


def plant(pieces: list[Piece], wheel: Wheel, share: float, rng: np.random.Generator, k: int = PLANT_K, turn: int = PLANT_TURN, start: int = PLANT_START, frames: bool = False, merge_pf: bool = False) -> list[Piece]:
    """The manuscript's pieces with a share of their first (and with frames last) units rewritten by the machine."""
    firsts: dict[Key, int] = {}
    lasts: dict[Key, int] = {}
    for p in pieces:
        for w in p.words:
            firsts[w.first] = firsts.get(w.first, 0) + 1
            lasts[w.last] = lasts.get(w.last, 0) + 1
    writers = {"F": writer(firsts, "F"), "L": writer(lasts, "L")}
    keys = list(firsts)
    weights = np.array([firsts[x] for x in keys], dtype=float)
    weights /= weights.sum()
    row_f = channel_sets(wheel, "row", "F", 0, POSITIONS, merge_pf)
    inner_f = [channel_sets(wheel, f"ring{r}", "F", turn, POSITIONS, merge_pf) for r in (3, 4)]
    row_l = channel_sets(wheel, "row", "L", 0, POSITIONS, merge_pf)
    inner_l = [channel_sets(wheel, f"ring{r}", "L", turn, POSITIONS, merge_pf) for r in (3, 4)]
    out = []
    for p in pieces:
        s = start if rng.random() < START_SHARE else int(rng.integers(POSITIONS))
        words = []
        for w in p.words:
            roll = rng.random()
            step = k - 1 if roll < SLIP else k + 1 if roll < 2 * SLIP else 2 * k if roll < 2 * SLIP + OMIT else k
            s = (s + step) % POSITIONS
            if rng.random() >= share:
                words.append(w)
                continue
            channels = [c for c, x in enumerate((row_f[s], inner_f[0][s], inner_f[1][s])) if x]
            if not channels:
                words.append(w)
                continue
            pick = channels[int(rng.integers(len(channels)))]
            first = writers["F"]((row_f[s], inner_f[0][s], inner_f[1][s])[pick], rng)
            last = w.last
            backs = (row_l[s], inner_l[0][s], inner_l[1][s])
            if frames and backs[pick]:
                last = writers["L"](backs[pick], rng) or last
            first = first or w.first
            if rng.random() < COPY:
                first = keys[int(rng.choice(len(keys), p=weights))]
            words.append(Word(first, last, w.written))
        out.append(Piece(p.page, words, p.letter))
    return out


def writer(counts: dict[Key, int], head: str):
    """sign set -> a category the canon lets show one of its signs, as often as the manuscript writes it."""
    keys = list(counts)
    shown = [({r[-1] for r in key} if head == "L" else {r[0] for r in key}) for key in keys]

    def write(signs: frozenset[str], rng: np.random.Generator) -> Key | None:
        sign = sorted(signs)[int(rng.integers(len(signs)))]
        able = [i for i, s in enumerate(shown) if sign in s]
        if not able:
            return None
        weights = np.array([counts[keys[i]] for i in able], dtype=float)
        return keys[able[int(rng.choice(len(able), p=weights / weights.sum()))]]

    return write


def generate(spec: Spec, enc: Encoded, P: Params, rng: np.random.Generator) -> dict[str, np.ndarray]:
    """Texts of the manuscript's shape written by one fitted config (P has one config): observations per head."""
    E = emissions(P, spec)
    S = spec.states
    N, T = enc.obs[spec.heads[0]].shape
    s = rng.choice(S, size=N, p=P.pi0[0])
    out = {h: np.full((N, T), len(enc.cats[h]), dtype=np.int32) for h in spec.heads}
    probs = np.r_[P.w[0], P.eps[0]]
    for t in range(T):
        if t:
            comp = rng.choice(5, size=N, p=probs / probs.sum())
            jumped = rng.choice(S, size=N, p=P.pi[0])
            shift = np.where(comp < 4, P.shifts[0][np.minimum(comp, 3)], 0)
            s = np.where(comp < 4, (s + shift) % S, jumped)
        for h in spec.heads:
            present = enc.obs[h][:, t] < len(enc.cats[h])
            if not present.any():
                continue
            cum = np.cumsum(E[h][0][s], axis=1)
            draw = (rng.random(N)[:, None] < cum).argmax(1)
            out[h][:, t] = np.where(present, draw, out[h][:, t])
    return out


def tables(obs: dict[str, np.ndarray], enc: Encoded, back: str | None) -> dict[str, float | None]:
    """The tables of the text the model must repeat, on observations of the encoded shape."""
    cats = enc.cats
    F = obs["F"]
    N = len(enc.lengths)
    idx = np.arange(N)
    shows = lambda key, x: any(r[0] == x for r in key)  # noqa: E731
    e_class = np.array([all(r[0] == "e" for r in key) for key in cats["F"]] + [False])
    k_class = np.array([shows(key, "k") and not shows(key, "t") for key in cats["F"]] + [False])
    t_class = np.array([shows(key, "t") and not shows(key, "k") for key in cats["F"]] + [False])
    early = np.zeros_like(F, dtype=bool)
    late = np.zeros_like(F, dtype=bool)
    for i, n in enumerate(enc.lengths):
        if n >= 4:
            early[i, 1:3] = True
            late[i, n - 1: n + 1] = True
    out: dict[str, float | None] = {}
    out["e first, start - end"] = float(e_class[F][early].mean() - e_class[F][late].mean())
    kt_early = k_class[F][early].sum() + t_class[F][early].sum()
    kt_late = k_class[F][late].sum() + t_class[F][late].sum()
    out["t of k|t first, end - start"] = float(t_class[F][late].sum() / kt_late - t_class[F][early].sum() / kt_early) if kt_early and kt_late else None
    pairs = [("o", "l"), ("l", "d"), ("d", "r")]
    single = {x: np.array([all(r == (x,) for r in key) for key in cats["F"]] + [False]) for x in "oldr"}
    count = 0
    total = 0
    for i, n in enumerate(enc.lengths):
        for j in range(1, n):
            total += 1
            a, b = F[i, j], F[i, j + 1]
            count += any(single[x][a] and single[y][b] for x, y in pairs)
    out["o l d r neighbours per 1000"] = 1000 * count / max(total, 1)
    if "S" in obs:
        S_ = obs["S"][:, 0]
        has = S_ < len(cats["S"])
        out["extra sign -> first unit (bits)"] = mutual(S_[has], F[idx[has], 1])
    if "L" in obs:
        L = obs["L"]
        a_family = np.array([any(canon.A_FAMILY.fullmatch(r[0]) for r in key) for key in cats["L"]] + [False])
        offset = 2 if back == "next" else 1
        last_cols = [(i, j + offset) for i, n in enumerate(enc.lengths) for j in range(n)]
        a_early = [a_family[L[i, t]] for i, t in last_cols if enc.lengths[i] >= 4 and t - offset in (0, 1)]
        a_late = [a_family[L[i, t]] for i, t in last_cols if enc.lengths[i] >= 4 and t - offset in (enc.lengths[i] - 2, enc.lengths[i] - 1)]
        out["a family last, end - start"] = float(np.mean(a_late) - np.mean(a_early))
        before = [L[i, j + offset] for i, n in enumerate(enc.lengths) for j in range(n - 1)]
        after = [F[i, j + 2] for i, n in enumerate(enc.lengths) for j in range(n - 1)]
        out["seam last -> next first (bits)"] = mutual(np.array(before), np.array(after))
    else:
        out["a family last, end - start"] = None
        out["seam last -> next first (bits)"] = None
    return out


def mutual(a: np.ndarray, b: np.ndarray) -> float:
    if len(a) == 0:
        return 0.0
    joint: dict = {}
    for x, y in zip(a.tolist(), b.tolist()):
        joint[x, y] = joint.get((x, y), 0) + 1
    n = len(a)
    pa = np.bincount(a)
    pb = np.bincount(b)
    return float(sum(c / n * math.log2(c * n / (pa[x] * pb[y])) for (x, y), c in joint.items()))


def repeat(result: dict, pieces: list[Piece], variant: str, rng: np.random.Generator) -> dict:
    """The tables on the text and on GENERATED texts of the best model; for B also on the text read with full cats."""
    spec, enc, P = result["fit"]
    back = VARIANTS[variant]["back"]
    full = encode(pieces, ("F", "L", "S"), back or "own")
    text = tables(full.obs, full, back or "own")
    made = [tables(generate(spec, enc, P, rng), enc, back) for _ in range(GENERATED)]
    model = {key: (None if any(m.get(key) is None for m in made) else float(np.mean([m[key] for m in made]))) for key in text}
    return {"text": text, "model": model}


def text_of(name: str, pieces: list[Piece], wheel: Wheel, seed: int) -> tuple[list[Piece], Wheel]:
    """A text of a job: manuscript, plant, wheel<i> (the text with shuffled wheel i), line<i>, seam<i>, place<i>."""
    kind = re.match(r"[a-z]+", name).group(0)
    number = int(name[len(kind):] or 0)
    rng = np.random.default_rng([seed, number, sum(map(ord, kind))])
    if kind in ("manuscript", "plant"):
        return pieces, wheel
    if kind == "wheel":
        return pieces, wheel.shuffled(rng)
    if kind == "line":
        return shuffle_in_pieces(pieces, rng), wheel
    if kind == "seam":
        return seam_null(pieces, rng), wheel
    if kind == "place":
        return place_null(pieces, rng), wheel
    raise ValueError(f"unknown text {name!r}")


def expand(names: list[str]) -> list[str]:
    """wheel0-18 -> wheel0 .. wheel18."""
    out = []
    for name in names:
        m = re.fullmatch(r"([a-z]+)(\d+)-(\d+)", name)
        out += [f"{m.group(1)}{i}" for i in range(int(m.group(2)), int(m.group(3)) + 1)] if m else [name]
    return out


def summary_row(name: str, result: dict) -> dict:
    row = {k: v for k, v in result.items() if k not in ("fit", "warm")}
    row["text"] = name
    return row


def run_texts(args: argparse.Namespace, pieces: list[Piece], wheel: Wheel, planted: dict | None) -> list[dict]:
    rows = []
    for name in expand(args.texts):
        started = time.time()
        text, w = text_of(name, pieces, wheel, args.seed)
        result = solve(text, args.variant, w, args.states, args.top, ks=args.ks, seed=args.seed, merge_pf=args.merge_pf, iterations=args.iterations)
        row = summary_row(name, result)
        row["seconds"] = round(time.time() - started, 1)
        if name in ("manuscript", "plant"):
            row["repeat"] = repeat(result, text, args.variant, np.random.default_rng(args.seed))
        if planted:
            row["planted"] = planted
        rows.append(row)
        print("RESULT " + json.dumps(row), flush=True)
        print_row(row)
    return rows


def print_row(row: dict) -> None:
    s2 = "" if row.get("stage2") is None else f"  stage 2 gain {row['stage2']:+.4f} at k {row['best_k2']} turn {row['best_turn']} (first word at {row['start2']}), page turn {row['pageturn']:+.4f}"
    print(f"  {row['text']:<11} {row['words']:>6} words  free {row['free_bits']:.4f} bits  stage 1 gain {row['stage1']:+.4f} at k {row['best_k']} (first word at {row['start']}){s2}  [{row['seconds']} s]", flush=True)
    if "repeat" in row:
        for key, value in row["repeat"]["text"].items():
            model = row["repeat"]["model"][key]
            print(f"      {key:<36} text {'n/a' if value is None else f'{value:+.4f}'}   model {'n/a' if model is None else f'{model:+.4f}'}")


def main() -> None:
    args = parse_args()
    if args.mode == "check-summary":
        check_summary(args.files)
        return
    if args.mode == "summary":
        summary(args)
        return
    if args.mode == "jobs":
        for line in job_lines(args.variants, args.forms, args.hand_sets, args.nulls, args.unit):
            print(line)
        return
    print(__doc__.split("\n\n")[0].strip())
    print(PREDICTION, flush=True)
    set_unit(args.unit)
    wheel = load_wheel(args.r_twelve, args.merge_pf)
    pieces = manuscript(args.form, args.hands, args.q_strip, args.merge_pf)
    planted = None
    if args.mode == "check":
        rng = np.random.default_rng([args.seed, int(args.f * 100)])
        pieces = plant(pieces, wheel, args.f, rng, args.plant_k, args.plant_turn, args.plant_start, args.plant == "frames", args.merge_pf)
        planted = {"f": args.f, "k": args.plant_k, "turn": args.plant_turn, "first_word": (args.plant_start + args.plant_k) % POSITIONS, "frames": args.plant == "frames"}
    print(f"form {args.form}, hands {args.hands}, variant {args.variant}, states {args.states}, unit {args.unit}, {len(pieces)} pieces" + (f", plant {planted}" if planted else ""), flush=True)
    if args.mode == "run" and args.stage != "all":
        run_piece(args, pieces, wheel)
        return
    rows = run_texts(args, pieces, wheel, planted)
    if args.checkpoint:
        save(args.checkpoint, {"finished": True, "mode": args.mode, "form": args.form, "hands": args.hands, "variant": args.variant, "states": args.states, "unit": args.unit, "rows": rows})


def piece_name(variant: str, form: str, hands: str, text: str, stage: str, rank: int = 0, unit: str = "frame", part: int = 0) -> str:
    """solverkolo_<variant>_<form>_h<hands>_<text>[_word]_s1p<part> | _s2r<rank>: one queue job, one text, one piece."""
    return f"solverkolo_{variant}_{form}_h{hands}_{text}" + ("_word" if unit == "word" else "") + (f"_s1p{part}" if stage == "1" else f"_s2r{rank}")


def part_ks(part: int, states: int) -> list[int]:
    """The steps of stage 1 piece `part` of PARTS (consecutive blocks)."""
    size = -(-states // PARTS)
    return list(range(part * size, min((part + 1) * size, states)))


def ranked_warm(warms: list[dict], rank: int) -> dict:
    """From the PARTS stage 1 pieces: the k at `rank` by the sieve over all of them, as a warm start of one k."""
    found = sorted(((score, p, j) for p, warm in enumerate(warms) for j, score in enumerate(warm["sieve"])), reverse=True)
    if rank >= len(found):
        raise ValueError(f"rank {rank} but stage 1 chose {len(found)} k")
    _, p, j = found[rank]
    warm = warms[p]
    pick = [0, j + 1]
    return {"ks": [warm["ks"][j]], **{key: [warm[key][i] for i in pick] for key in ("w", "eps", "pi", "pi0")}, "b": {h: [x[i] for i in pick] for h, x in warm["b"].items()}}


def run_piece(args: argparse.Namespace, pieces: list[Piece], wheel: Wheel) -> None:
    """
    One text, one stage (a queue job): stage 1 saves its row and what stage 2 starts from; stage 2 (one rank of the
    k stage 1 chose) reads stage 1's checkpoint from the store and waits in the queue (not yet) until it is there.
    """
    (name,) = expand(args.texts)
    started = time.time()
    progress = Progress(args.checkpoint.stem, args.stage) if args.checkpoint else None
    text, w = text_of(name, pieces, wheel, args.seed)
    record = {"finished": True, "mode": "run", "stage": args.stage, "rank": args.rank, "part": args.part, "form": args.form, "hands": args.hands, "variant": args.variant, "states": args.states, "unit": args.unit, "text": name}
    if args.stage == "1":
        ks = part_ks(args.part, args.states)
        result = stage_one(text, args.variant, w, args.states, args.top, ks, args.seed, args.merge_pf, args.iterations, progress)
        record["warm"] = result["warm"]
    else:
        import lamac

        warms = []
        for part in range(PARTS):
            first = CHECKPOINTS / f"{piece_name(args.variant, args.form, args.hands, name, '1', part=part, unit=args.unit)}.json"
            lamac.pull_checkpoint(first)
            if not first.exists():
                lamac.not_yet(f"stage 1 has no checkpoint {first}: queue stage 2 after stage 1")
            warms.append(json.loads(first.read_text())["warm"])
        result = stage_two(text, args.variant, w, ranked_warm(warms, args.rank), [0], args.seed, args.merge_pf, args.iterations, progress)
    row = summary_row(name, result)
    row["seconds"] = round(time.time() - started, 1)
    last = args.stage == "2" or not VARIANTS[args.variant]["inner"]
    if name == "manuscript" and last:
        row["repeat"] = repeat(result, text, args.variant, np.random.default_rng(args.seed))
    record["row"] = row
    print("RESULT " + json.dumps(row), flush=True)
    if args.stage == "1":
        print_row({**row, "stage2": None})
    else:
        print(f"  {name:<11} stage 2 rank {args.rank}: gain {row['stage2']:+.4f} at k {row['best_k2']} turn {row['best_turn']} (first word at {row['start2']}), page turn {row['pageturn']:+.4f}  [{row['seconds']} s]", flush=True)
    if args.checkpoint:
        save(args.checkpoint, record)
    if progress is not None:
        progress.finish()


def save(path: Path, record: dict) -> None:
    """The finished record onto the disk and into the store (as seam_constraints.save)."""
    data = json.dumps(record).encode()
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    tmp.write_bytes(data)
    tmp.replace(path)
    import lamac

    lamac.push_checkpoint_bytes(path.stem, data, force=True)


@dataclass
class Progress:
    """
    The status of a queue job, its head in the form lamac_view.PROGRESS reads: the work of the stage is counted
    before it runs (expect: EM passes in walking configs, the sieve's k), so the percent runs on as it is done.
    lamac.put_status lets one through every STATUS_EVERY seconds; finish is forced.
    """

    name: str
    stage: str
    total: float = 0.0
    done: float = 0.0
    started: float = field(default_factory=time.time)

    def expect(self, work: float) -> None:
        self.total += work

    def advance(self, work: float, step: int, steps: int, what: str) -> None:
        self.done += work
        self.put(step, steps, what)

    def finish(self) -> None:
        self.done = self.total
        self.put(1, 1, "done", force=True)

    def put(self, step: int, steps: int, what: str, force: bool = False) -> None:
        import lamac

        now = time.time()
        elapsed = now - self.started
        speed = self.done / max(elapsed, 1e-9)
        left = f"{(self.total - self.done) / speed / 60:.0f} min" if self.done else "?"
        pct = 100 * self.done / self.total if self.total else 100.0
        head = f"{self.name} @{lamac.machine_name()}  stage{self.stage} {step}/{steps} {what}  {pct:.0f}%  {speed:,.2f} conf/s  left {left}  running {elapsed / 60:.0f} min  {time.strftime('%H:%M:%S')}"
        lamac.put_status(self.name, head + "\n", STATUS_DIR, force=force)


def family_verdict(rows: list[dict], key: str, required: tuple[str, ...] = ("wheel", "seam", "place")) -> dict | None:
    """The best gain of the real text and wheel against the nulls' best gains of the same family."""
    real = next((r for r in rows if r["text"] in ("manuscript", "plant")), None)
    if real is None or real.get(key) is None:
        return None
    value = real[key]
    groups = {}
    for kind in ("wheel", "seam", "place", "line"):
        found = [r[key] for r in rows if r["text"].startswith(kind) and r.get(key) is not None]
        if found:
            groups[kind] = {"n": len(found), "max": max(found), "above": sum(value > x for x in found)}
    finding = all(kind in groups and groups[kind]["above"] == groups[kind]["n"] for kind in required)
    return {"value": value, "nulls": groups, "finding": finding}


def check_summary(files: list[str]) -> None:
    print(__doc__.split("\n\n")[0].strip())
    print(PREDICTION)
    rows_by_f: dict[tuple, list[dict]] = {}
    for name in files:
        text = Path(name).read_text()
        header = re.search(r"variant (\w+), states \d+, (?:unit (\w+), )?", text)
        variant, unit = (header.group(1), header.group(2) or "word") if header else ("B", "word")
        for line in text.splitlines():
            if line.startswith("RESULT "):
                row = json.loads(line[7:])
                planted = row["planted"]
                rows_by_f.setdefault((unit, variant, "frames" if planted.get("frames") else "front", planted["f"]), []).append(row)
    for (unit, variant, how, f), rows in sorted(rows_by_f.items()):
        plant_row = next((r for r in rows if r["text"] == "plant"), None)
        if plant_row is None:
            print(f"\nunit {unit}, variant {variant}, plant {how}, F = {f}: no plant row yet ({len(rows)} texts)")
            continue
        planted = plant_row["planted"]
        print(f"\nunit {unit}, variant {variant}, plant {how}, F = {f}: planted k {planted['k']}, turn {planted['turn']}, first word at {planted['first_word']}; {len(rows)} texts")
        for r in rows:
            if r["text"] == "plant":
                print_row({**r, "repeat": r.get("repeat", {"text": {}, "model": {}})})
        found_k = plant_row.get("best_k2", plant_row["best_k"])
        k_ok = found_k == planted["k"]
        turn = plant_row.get("best_turn")
        start = plant_row.get("start2", plant_row["start"])
        shift = (start - planted["first_word"]) % POSITIONS
        turn_shift = None if turn is None else (turn - planted["turn"]) % POSITIONS
        near = lambda d, q: min((d - q) % POSITIONS, (q - d) % POSITIONS) <= 1  # noqa: E731
        exact = turn_shift is not None and near(turn_shift, 0) and near(shift, 0)
        alias = turn_shift is not None and any(near(turn_shift, q) and near(shift, q) for q in (PLACES, 2 * PLACES, 3 * PLACES))
        print(f"  found k {found_k} ({'yes' if k_ok else 'NO'}), turn {turn}, first word at {start}: " + ("within a click" if exact else "the planted setting a quarter on (the row cannot tell, only ring 1 and place 9 can)" if alias else "NO"))
        for key in ("stage1", "stage2", "pageturn"):
            verdict = family_verdict(rows, key)
            if verdict:
                nulls = ", ".join(f"{kind} {g['above']}/{g['n']} below (max {g['max']:+.4f})" for kind, g in verdict["nulls"].items())
                print(f"  {key:<9} plant {verdict['value']:+.4f}; {nulls}; {'FOUND' if verdict['finding'] else 'not found'}")


def merged_rows(records: list[dict]) -> tuple[list[dict], int]:
    """
    The pieces of every text joined into one row: the PARTS stage 1 pieces (gains over every k, the best k and its
    start), the best of the TOP stage 2 ranks; and how many texts still lack a piece.
    """
    by_text: dict[str, dict] = {}
    for record in records:
        if "rows" in record:
            for row in record["rows"]:
                by_text[row["text"]] = {"one": {0: row}, "two": [row] if row.get("stage2") is not None else [], "whole": True}
            continue
        entry = by_text.setdefault(record["text"], {"one": {}, "two": [], "whole": False})
        if record["stage"] == "1":
            entry["one"][record.get("part", 0)] = record["row"]
        else:
            entry["two"].append(record["row"])
    inner = VARIANTS[records[0]["variant"]]["inner"]
    rows, missing = [], 0
    for name, entry in by_text.items():
        if not entry["whole"] and (len(entry["one"]) < PARTS or (inner and len(entry["two"]) < TOP)):
            missing += 1
            continue
        parts = [entry["one"][i] for i in sorted(entry["one"])]
        best_part = max(parts, key=lambda r: r["stage1"])
        row = dict(best_part)
        row["ks"] = [k for r in parts for k in r["ks"]]
        row["gains"] = [g for r in parts for g in r["gains"]]
        row["seconds"] = sum(r.get("seconds", 0) for r in parts + entry["two"])
        if entry["two"]:
            best = max(entry["two"], key=lambda r: r["stage2"])
            for key in ("stage2", "best_k2", "best_turn", "turn_gains", "start2", "repeat"):
                if key in best:
                    row[key] = best[key]
            row["pageturn"] = max(r["pageturn"] for r in entry["two"])
        row["text"] = name
        rows.append(row)
    return rows, missing


def summary(args: argparse.Namespace) -> None:
    print(__doc__.split("\n\n")[0].strip())
    print(PREDICTION)
    found: dict[tuple, list[dict]] = {}
    for path in sorted(CHECKPOINTS.glob("solverkolo_*.json")):
        record = json.loads(path.read_text())
        if record.get("variant") != args.variant or record.get("mode") != "run" or record.get("unit", "frame") != args.unit:
            continue
        found.setdefault((record["form"], record["hands"]), []).append(record)
    print(f"variant {args.variant}, unit {args.unit}")
    required = ("seam", "place") if VARIANTS[args.variant]["emission"] == "free" else ("wheel", "seam", "place")
    for (form, hands), records in sorted(found.items()):
        rows, missing = merged_rows(records)
        real = next((r for r in rows if r["text"] == "manuscript"), None)
        print(f"\n{form}, hands {hands}: {len(rows)} texts whole" + (f", {missing} with pieces missing" if missing else ""))
        if real:
            print_row(real)
        for key in ("stage1", "stage2", "pageturn"):
            verdict = family_verdict(rows, key, required)
            if verdict:
                nulls = ", ".join(f"{kind} {g['above']}/{g['n']} below (max {g['max']:+.4f})" for kind, g in verdict["nulls"].items())
                print(f"  {key:<9} manuscript {verdict['value']:+.4f}; {nulls}; {'FINDING' if verdict['finding'] else 'no finding'}")


def texts_of(variant: str, nulls: int) -> list[str]:
    """The texts of one family: the manuscript, the shuffled wheels (B variants), nulls (b) and (c), and (a)."""
    wheels = [f"wheel{i}" for i in range(WHEELS)] if VARIANTS[variant]["emission"] == "wheel" else []
    return ["manuscript", *wheels, *(f"seam{i}" for i in range(nulls)), *(f"place{i}" for i in range(nulls)), *(f"line{i}" for i in range(max(1, nulls // 2)))]


def job_lines(variants: list[str], forms: list[str], hand_sets: list[str], nulls: int, unit: str = "frame") -> list[str]:
    """
    One queue line per text and stage: every stage 1 piece first, then the TOP stage 2 pieces of every text of the B
    variants (a stage 2 piece taken before its stage 1 is done goes back into the queue, not yet).
    """
    first, second = [], []
    for variant in variants:
        for form in forms:
            for hands in hand_sets:
                for text in texts_of(variant, nulls):
                    base = ["solverkolo:", "run", "--stage", "1", "--form", form, "--hands", hands, "--variant", variant, "--texts", text] + (["--unit", unit] if unit != "frame" else [])
                    for part in range(PARTS):
                        first.append(" ".join(base + ["--part", str(part), "--job", piece_name(variant, form, hands, text, "1", unit=unit, part=part)]))
                    if VARIANTS[variant]["inner"]:
                        for rank in range(TOP):
                            line = base[:3] + ["2", "--rank", str(rank)] + base[4:]
                            second.append(" ".join(line + ["--job", piece_name(variant, form, hands, text, "2", rank, unit)]))
    return first + second


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("mode", choices=("run", "check", "check-summary", "summary", "jobs"))
    p.add_argument("files", nargs="*", help="check-summary: the outputs of the check parts")
    p.add_argument("--form", default="standing")
    p.add_argument("--hands", default="2")
    p.add_argument("--variant", choices=tuple(VARIANTS), default="B")
    p.add_argument("--states", type=int, choices=(PLACES, POSITIONS), default=POSITIONS)
    p.add_argument("--texts", nargs="+", default=["manuscript"])
    p.add_argument("--stage", choices=("all", "1", "2"), default="all", help="run: both stages, or one piece (a queue job, one text)")
    p.add_argument("--rank", type=int, default=0, help="run --stage 2: which of the TOP k of the sieve over the PARTS stage 1 pieces")
    p.add_argument("--part", type=int, default=0, help="run --stage 1: which block of PARTS of the steps k")
    p.add_argument("--top", type=int, default=TOP)
    p.add_argument("--ks", type=int, nargs="+", default=None, help="the steps scanned (default every step); smoke tests only")
    p.add_argument("--iterations", type=int, default=ITERATIONS)
    p.add_argument("--seed", type=int, default=SEED)
    p.add_argument("--f", type=float, default=0.5, help="check: the share of words the machine writes")
    p.add_argument("--plant", choices=("front", "frames"), default="front")
    p.add_argument("--plant-k", type=int, default=PLANT_K)
    p.add_argument("--plant-turn", type=int, default=PLANT_TURN)
    p.add_argument("--plant-start", type=int, default=PLANT_START)
    p.add_argument("--unit", choices=("frame", "word"), default="frame", help="what F and L show: the front and back frame (lamac_ramstav's cut) or the first and last unit of the word")
    p.add_argument("--q-strip", action="store_true")
    p.add_argument("--merge-pf", action="store_true")
    p.add_argument("--r-twelve", action="store_true")
    p.add_argument("--job", default=None, help="queue job name (the runner names the checkpoint by it)")
    p.add_argument("--variants", nargs="+", default=["A", "B", "Bs"], help="jobs: the variants")
    p.add_argument("--forms", nargs="+", default=["written", "clean", "careful", "loose", "standing", "bucket"], help="jobs: the forms (metrics.STACKS)")
    p.add_argument("--hand-sets", nargs="+", default=["1", "2", "3"], help="jobs: the hands, one family each")
    p.add_argument("--nulls", type=int, default=9, help="jobs: draws of nulls (b) and (c) each, (a) half as many")
    p.add_argument("--checkpoint", type=Path, default=None)
    return p.parse_args()


if __name__ == "__main__":
    main()
